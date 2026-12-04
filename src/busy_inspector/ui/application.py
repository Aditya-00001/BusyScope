import gi

gi.require_version("Gtk", "4.0")
from gi.repository import Gtk

from busy_inspector.ui.main_window import MainWindow


class BusyInspectorApplication(Gtk.Application):
    def __init__(self):
        super().__init__(
            application_id="io.github.busyinspector.App"
        )

    def do_activate(self):
        window = self.props.active_window

        if window is None:
            window = MainWindow(self)

        window.present()


def main():
    application = BusyInspectorApplication()
    return application.run(None)


if __name__ == "__main__":
    raise SystemExit(main())
