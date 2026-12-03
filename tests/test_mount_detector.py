
from pathlib import Path

import pytest

from busy_inspector.mount_detector import (
    MountInfo,
    parse_mountinfo,
    find_mount_for_path,
    is_mountpoint,
)


SAMPLE_MOUNTINFO = """
25 1 8:1 / / rw,relatime - ext4 /dev/sda1 rw
26 25 8:2 / /media/usb rw,nosuid - vfat /dev/sdb1 rw
27 25 8:3 / /media/usb/My\\040Data rw - ext4 /dev/sdc1 rw
"""


def test_parse_mountinfo():
    mounts = parse_mountinfo(SAMPLE_MOUNTINFO)

    assert len(mounts) == 3
    assert mounts[0].mount_point == Path("/")
    assert mounts[1].mount_point == Path("/media/usb")
    assert mounts[1].fs_type == "vfat"
    assert mounts[1].source == "/dev/sdb1"


def test_decode_mountpoint_with_spaces():
    mounts = parse_mountinfo(SAMPLE_MOUNTINFO)

    assert mounts[2].mount_point == Path(
        "/media/usb/My Data"
    )


def test_find_most_specific_mount(tmp_path):
    root = tmp_path / "root"
    usb = root / "media" / "usb"

    usb.mkdir(parents=True)

    target = usb / "document.txt"
    target.write_text("test")

    mounts = [
        MountInfo(
            1, 0, "8:1", "/", root, "ext4", "/dev/sda1"
        ),
        MountInfo(
            2, 1, "8:2", "/", usb, "vfat", "/dev/sdb1"
        ),
    ]

    result = find_mount_for_path(str(target), mounts)

    assert result.mount_point == usb
    assert result.source == "/dev/sdb1"


def test_is_mountpoint(tmp_path):
    mount = tmp_path / "usb"
    mount.mkdir()

    mounts = [
        MountInfo(
            1, 0, "8:2", "/", mount, "vfat", "/dev/sdb1"
        )
    ]

    assert is_mountpoint(str(mount), mounts)
    assert not is_mountpoint(str(tmp_path), mounts)


def test_nonexistent_path_raises():
    with pytest.raises(FileNotFoundError):
        find_mount_for_path("/this/path/does/not/exist")
