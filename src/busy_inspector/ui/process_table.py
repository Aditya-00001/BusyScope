import gi

gi.require_version("Gtk", "4.0")
from gi.repository import Gtk, Pango


class ProcessTable:
    COLUMNS = [
        ("PID", 8, False),
        ("Process", 20, True),
        ("User", 16, False),
        ("Memory", 12, False),
        ("Access", 24, True),
    ]

    def __init__(self):
        self.widget = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=0,
        )

        self.header = self._create_row(
            [column[0] for column in self.COLUMNS],
            heading=True,
        )
        self.header.set_margin_top(10)
        self.header.set_margin_bottom(10)
        self.widget.append(self.header)

        self.list_box = Gtk.ListBox()
        self.list_box.set_selection_mode(
            Gtk.SelectionMode.SINGLE
        )
        self.list_box.add_css_class("boxed-list")

        self.widget.append(self.list_box)

    def _create_row(self, values, heading=False):
        row = Gtk.Box(
            orientation=Gtk.Orientation.HORIZONTAL,
            spacing=16,
        )
        row.set_hexpand(True)
        row.set_margin_start(12)
        row.set_margin_end(12)

        for (column, width, expand), value in zip(
            self.COLUMNS, values
        ):
            label = Gtk.Label(label=value)
            label.set_xalign(0)
            label.set_width_chars(width)
            label.set_max_width_chars(width)
            label.set_ellipsize(Pango.EllipsizeMode.END)
            label.set_hexpand(expand)

            if heading:
                label.add_css_class("heading")
            else:
                label.set_tooltip_text(value)

            row.append(label)

        return row

    def clear(self):
        while child := self.list_box.get_first_child():
            self.list_box.remove(child)

    def show_empty(self, message):
        self.clear()

        label = Gtk.Label(label=message)
        label.set_margin_top(32)
        label.set_margin_bottom(32)
        label.add_css_class("dim-label")

        self.list_box.append(label)

    def show_processes(self, processes):
        self.clear()

        for process in processes:
            info = process.info

            memory_mb = info.memory_rss_kb / 1024

            values = [
                str(info.pid),
                info.name,
                info.username,
                f"{memory_mb:.1f} MiB",
                ", ".join(process.access) or "Unknown",
            ]

            content = self._create_row(values)

            row = Gtk.ListBoxRow()
            row.set_child(content)

            row.busy_process = process

            self.list_box.append(row)

    def get_selected_process(self):
        row = self.list_box.get_selected_row()

        if row is None:
            return None

        return getattr(row, "busy_process", None)
