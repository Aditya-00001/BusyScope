import sys

import gi

gi.require_version("Gtk", "4.0")
from gi.repository import Gio, Gtk

from busy_inspector.ui.main_window import MainWindow


class BusyInspectorApplication(Gtk.Application):
    def __init__(self):
        super().__init__(
            application_id="io.github.busyinspector.App",
            flags=Gio.ApplicationFlags.HANDLES_COMMAND_LINE,
        )

        self.initial_path = None
        self.window = None

    def do_command_line(self, command_line):
        arguments = command_line.get_arguments()

        # The last argument is the supplied path, whether or not
        # get_arguments() includes the executable name.
        if arguments:
            self.initial_path = arguments[-1]

        self.activate()
        return 0

    def do_activate(self):
        if self.window is None:
            self.window = MainWindow(self)

        if self.initial_path:
            self.window.path_entry.set_text(self.initial_path)

            # Automatically scan the path received from Nautilus.
            self.window.on_scan_clicked()

            self.initial_path = None

        self.window.present()


def main():
    application = BusyInspectorApplication()
    return application.run(sys.argv)


if __name__ == "__main__":
    raise SystemExit(main())
