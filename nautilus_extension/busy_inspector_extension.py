
import shutil
import subprocess
from pathlib import Path

import gi

gi.require_version("Nautilus", "4.1")
from gi.repository import GObject, Nautilus


def find_launcher():
    # Installed application.
    installed_launcher = shutil.which("busy-inspector")

    if installed_launcher:
        return installed_launcher

    # Development application.
    project_root = Path(__file__).resolve().parents[1]
    development_launcher = project_root / "scripts" / "busy-inspector"

    if development_launcher.is_file():
        return str(development_launcher)

    return None


class BusyInspectorExtension(
    GObject.GObject,
    Nautilus.MenuProvider,
):
    def __init__(self):
        super().__init__()

    def _get_local_path(self, file_info):
        location = file_info.get_location()

        if location is None:
            return None

        return location.get_path()

    def _launch_inspector(self, _menu_item, path):
        launcher = find_launcher()

        if not path or launcher is None:
            return

        try:
            subprocess.Popen(
                [launcher, path],
                stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                start_new_session=True,
            )
        except OSError:
            return

    def _create_menu_item(self, name, label, path):
        item = Nautilus.MenuItem(
            name=name,
            label=label,
        )

        item.connect(
            "activate",
            self._launch_inspector,
            path,
        )

        return item

    def get_file_items(self, files):
        if len(files) != 1:
            return []

        path = self._get_local_path(files[0])

        if path is None:
            return []

        return [
            self._create_menu_item(
                name="BusyInspectorExtension::InspectSelectedFile",
                label="Inspect selected file with Busy Inspector",
                path=path,
            )
        ]

    def get_background_items(self, current_folder):
        path = self._get_local_path(current_folder)

        if path is None:
            return []

        return [
            self._create_menu_item(
                name="BusyInspectorExtension::InspectFilesystem",
                label="Inspect containing filesystem with Busy Inspector",
                path=path,
            )
        ]
