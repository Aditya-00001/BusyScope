from pathlib import Path
from threading import Thread

import gi
from sympy import root

gi.require_version("Gtk", "4.0")
from gi.repository import Gtk, GLib

from busy_inspector.scanner import scan_path
from busy_inspector.mount_detector import scan_mount
from busy_inspector.ui.process_table import ProcessTable
from busy_inspector.process_controller import (
    terminate_process,
    ProcessControllerError,
)


class MainWindow(Gtk.ApplicationWindow):
    def __init__(self, application):
        super().__init__(
            application=application,
            title="Nautilus Busy Inspector",
        )

        self.set_default_size(1000, 680)
        self.set_size_request(700, 450)

        self._scan_running = False

        header = Gtk.HeaderBar()
        header.set_title_widget(
            Gtk.Label(label="Nautilus Busy Inspector")
        )
        self.set_titlebar(header)

        root = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=16,
        )
        root.set_margin_top(24)
        root.set_margin_bottom(24)
        root.set_margin_start(28)
        root.set_margin_end(28)
        self.set_child(root)

        heading = Gtk.Label()
        heading.set_markup(
            '<span size="x-large" weight="bold">'
            'Find processes using your files</span>'
        )
        heading.set_xalign(0)
        root.append(heading)

        description = Gtk.Label(
            label="Inspect open files, directories and mounted filesystems."
        )
        description.set_xalign(0)
        description.add_css_class("dim-label")
        root.append(description)

        # Path input and scan button.
        path_box = Gtk.Box(
            orientation=Gtk.Orientation.HORIZONTAL,
            spacing=10,
        )

        self.path_entry = Gtk.Entry()
        self.path_entry.set_placeholder_text(
            "Enter a file, directory or mount path..."
        )
        self.path_entry.set_hexpand(True)
        self.path_entry.set_text(str(Path.home()))
        self.path_entry.connect("activate", self.on_scan_clicked)

        self.scan_button = Gtk.Button(label="Scan")
        self.scan_button.add_css_class("suggested-action")
        self.scan_button.connect("clicked", self.on_scan_clicked)

        path_box.append(self.path_entry)
        path_box.append(self.scan_button)
        root.append(path_box)

        # Optional filesystem-wide scan.
        self.filesystem_check = Gtk.CheckButton(
            label="Scan the entire filesystem containing this path"
        )
        root.append(self.filesystem_check)

        results_heading = Gtk.Label(label="Detected processes")
        results_heading.set_xalign(0)
        results_heading.add_css_class("heading")
        root.append(results_heading)

        self.process_table = ProcessTable()
        
        self.process_table.list_box.connect(
            "row-selected",
            self.on_process_selected,
        )

        scroller = Gtk.ScrolledWindow()
        scroller.set_vexpand(True)
        scroller.set_policy(
            Gtk.PolicyType.AUTOMATIC,
            Gtk.PolicyType.AUTOMATIC,
        )
        scroller.set_child(self.process_table.widget)
        scroller.add_css_class("card")
        root.append(scroller)
        
        # Selected process details
        self.details_frame = Gtk.Frame(label="Process details")

        details_box = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=8,
        )
        details_box.set_margin_top(12)
        details_box.set_margin_bottom(12)
        details_box.set_margin_start(14)
        details_box.set_margin_end(14)

        self.details_label = Gtk.Label(
            label="Select a process above to inspect its details."
        )
        self.details_label.set_xalign(0)
        self.details_label.set_wrap(True)
        self.details_label.set_selectable(True)
        self.details_label.add_css_class("dim-label")

        details_box.append(self.details_label)
        
        # Process action buttons
        actions_box = Gtk.Box(
            orientation=Gtk.Orientation.HORIZONTAL,
            spacing=10,
        )

        self.terminate_button = Gtk.Button(
            label="Terminate"
        )
        self.terminate_button.set_sensitive(False)
        self.terminate_button.connect(
            "clicked",
            self.on_terminate_clicked,
        )

        self.force_kill_button = Gtk.Button(
            label="Force Kill"
        )
        self.force_kill_button.add_css_class("destructive-action")
        self.force_kill_button.set_sensitive(False)
        self.force_kill_button.connect(
            "clicked",
            self.on_force_kill_clicked,
        )

        actions_box.append(self.terminate_button)
        actions_box.append(self.force_kill_button)

        details_box.append(actions_box)
        
        self.details_frame.set_child(details_box)

        root.append(self.details_frame)

        self.status_label = Gtk.Label(label="Ready")
        self.status_label.set_xalign(0)
        self.status_label.add_css_class("dim-label")
        root.append(self.status_label)

        self.process_table.show_empty(
            "No scan results yet. Enter a path and select Scan."
        )

    def on_scan_clicked(self, *_args):
        if self._scan_running:
            return

        path = Path(
            self.path_entry.get_text()
        ).expanduser()

        if not path.exists():
            self.status_label.set_text(
                "Error: The specified path does not exist."
            )
            return

        if self.filesystem_check.get_active() and not path.is_dir():
            self.status_label.set_text(
                "Filesystem scanning requires a directory or mount path."
            )
            return

        self._scan_running = True
        self.terminate_button.set_sensitive(False)
        self.force_kill_button.set_sensitive(False)
        self.scan_button.set_sensitive(False)
        self.path_entry.set_sensitive(False)
        self.filesystem_check.set_sensitive(False)

        self.scan_button.set_label("Scanning...")
        self.status_label.set_text(
            f"Scanning {path}..."
        )

        scan_entire_filesystem = self.filesystem_check.get_active()

        worker = Thread(
            target=self._scan_worker,
            args=(str(path), scan_entire_filesystem),
            daemon=True,
        )
        worker.start()

    def _scan_worker(self, path, scan_entire_filesystem):
        try:
            if scan_entire_filesystem:
                result = scan_mount(path)
                processes = result.processes

                summary = (
                    f"Filesystem: {result.mount.mount_point} "
                    f"({result.mount.fs_type})"
                )
            else:
                processes = scan_path(path)
                summary = f"Scanned path: {path}"

            GLib.idle_add(
                self._scan_finished,
                processes,
                summary,
                None,
            )

        except Exception as exc:
            GLib.idle_add(
                self._scan_finished,
                [],
                "",
                str(exc),
            )

    def _scan_finished(self, processes, summary, error):
        self._scan_running = False

        self.scan_button.set_sensitive(True)
        self.path_entry.set_sensitive(True)
        self.filesystem_check.set_sensitive(True)
        self.scan_button.set_label("Scan")

        # Reset previously selected process details.
        self.details_label.set_text(
            "Select a process above to inspect its details."
        )
        self.details_label.add_css_class("dim-label")

        self.terminate_button.set_sensitive(False)
        self.force_kill_button.set_sensitive(False)

        if error:
            self.process_table.show_empty(
                "The scan could not be completed."
            )
            self.status_label.set_text(f"Scan failed: {error}")
            return GLib.SOURCE_REMOVE

        if processes:
            self.process_table.show_processes(processes)
        else:
            self.process_table.show_empty(
                "No processes detected."
            )

        self.status_label.set_text(
            f"{summary} — {len(processes)} process(es) detected."
        )

        return GLib.SOURCE_REMOVE

    def on_process_selected(self, _list_box, _row):
        process = self.process_table.get_selected_process()

        if process is None:
            self.details_label.set_text(
                "Select a process above to inspect its details."
            )
            self.terminate_button.set_sensitive(False)
            self.force_kill_button.set_sensitive(False)
            return

        info = process.info

        memory_mb = info.memory_rss_kb / 1024
        access = ", ".join(process.access) or "Unknown"

        details = (
            f"Process: {info.name}\n"
            f"PID: {info.pid}\n"
            f"User: {info.username}\n"
            f"Memory: {memory_mb:.2f} MiB\n"
            f"Access: {access}\n"
            f"Start time (kernel ticks): {info.start_time_ticks}\n\n"
            f"Command:\n{info.command}"
        )

        self.details_label.set_text(details)
        self.details_label.remove_css_class("dim-label")

        self.terminate_button.set_sensitive(True)
        self.force_kill_button.set_sensitive(True)
        
    def on_terminate_clicked(self, _button):
        process = self.process_table.get_selected_process()

        if process is None:
            return

        self.confirm_termination(process, force=False)


    def on_force_kill_clicked(self, _button):
        process = self.process_table.get_selected_process()

        if process is None:
            return

        self.confirm_termination(process, force=True)


    def confirm_termination(self, process, force):
        info = process.info

        if force:
            title = "Force terminate process?"
            action = "Force Kill"
            warning = (
                "SIGKILL immediately stops the process. "
                "It cannot clean up or save unsaved work."
            )
        else:
            title = "Terminate process?"
            action = "Terminate"
            warning = (
                "SIGTERM requests the process to shut down gracefully. "
                "The process may choose not to exit."
            )

        dialog = Gtk.MessageDialog(
            transient_for=self,
            modal=True,
            message_type=Gtk.MessageType.WARNING,
            buttons=Gtk.ButtonsType.NONE,
            text=title,
        )

        dialog.set_property(
            "secondary-text",
            f"Process: {info.name}\n"
            f"PID: {info.pid}\n"
            f"User: {info.username}\n\n"
            f"{warning}\n\n"
            "Make sure this process is safe to stop."
        )

        dialog.add_button("Cancel", Gtk.ResponseType.CANCEL)
        dialog.add_button(action, Gtk.ResponseType.ACCEPT)

        dialog.connect(
            "response",
            self.on_termination_confirmed,
            process,
            force,
        )

        dialog.present()


    def on_termination_confirmed(
        self,
        dialog,
        response_id,
        process,
        force,
    ):
        dialog.destroy()

        if response_id != Gtk.ResponseType.ACCEPT:
            return

        info = process.info

        try:
            terminate_process(
                pid=info.pid,
                expected_start_time_ticks=info.start_time_ticks,
                force=force,
            )

            action = "Force kill signal sent" if force else "Termination signal sent"

            self.status_label.set_text(
                f"{action} to {info.name} (PID {info.pid}). Refreshing..."
            )

            self.terminate_button.set_sensitive(False)
            self.force_kill_button.set_sensitive(False)

            # Allow the process time to exit before rescanning.
            GLib.timeout_add(700, self.refresh_after_termination)

        except ProcessControllerError as exc:
            self.status_label.set_text(
                f"Could not terminate PID {info.pid}: {exc}"
            )


    def refresh_after_termination(self):
        self.on_scan_clicked()
        return GLib.SOURCE_REMOVE
