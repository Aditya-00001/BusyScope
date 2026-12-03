
import os
import shutil
import subprocess

from dataclasses import dataclass
from pathlib import Path

from .process_info import get_process_info
from .scanner import BusyProcess, parse_fuser_output


@dataclass
class MountInfo:
    mount_id: int
    parent_id: int
    device: str
    root: str
    mount_point: Path
    fs_type: str
    source: str


@dataclass
class MountScanResult:
    mount: MountInfo
    processes: list[BusyProcess]


def decode_mount_field(value: str) -> str:
    """Decode octal escapes used in /proc/self/mountinfo."""

    return (
        value.replace(r"\040", " ")
        .replace(r"\011", "\t")
        .replace(r"\012", "\n")
        .replace(r"\134", "\\")
    )


def parse_mountinfo(content: str) -> list[MountInfo]:
    """Parse Linux mountinfo contents."""

    mounts = []

    for line in content.splitlines():
        fields = line.split()

        try:
            separator = fields.index("-")

            mount_id = int(fields[0])
            parent_id = int(fields[1])
            device = fields[2]

            root = decode_mount_field(fields[3])
            mount_point = Path(decode_mount_field(fields[4]))

            fs_type = fields[separator + 1]
            source = decode_mount_field(fields[separator + 2])

            mounts.append(
                MountInfo(
                    mount_id=mount_id,
                    parent_id=parent_id,
                    device=device,
                    root=root,
                    mount_point=mount_point,
                    fs_type=fs_type,
                    source=source,
                )
            )

        except (ValueError, IndexError):
            # Ignore malformed or incomplete records.
            continue

    return mounts


def list_mounts() -> list[MountInfo]:
    """Return all mount points visible in this process's mount namespace."""

    content = Path("/proc/self/mountinfo").read_text(
        encoding="utf-8"
    )

    return parse_mountinfo(content)


def find_mount_for_path(
    path: str,
    mounts: list[MountInfo] | None = None,
) -> MountInfo:
    """
    Find the most specific mounted filesystem containing a path.

    Returns the longest matching mount-point path.
    """

    target = Path(path).expanduser()

    if not target.exists():
        raise FileNotFoundError(f"Path does not exist: {target}")

    target = Path(os.path.realpath(target))

    if mounts is None:
        mounts = list_mounts()

    matches = []

    for mount in mounts:
        mount_path = Path(os.path.realpath(mount.mount_point))

        try:
            target.relative_to(mount_path)
            matches.append(mount)
        except ValueError:
            continue

    if not matches:
        raise RuntimeError(
            f"No mounted filesystem found for: {target}"
        )

    return max(
        matches,
        key=lambda mount: len(
            Path(os.path.realpath(mount.mount_point)).parts
        ),
    )


def is_mountpoint(
    path: str,
    mounts: list[MountInfo] | None = None,
) -> bool:
    """Check whether the given path itself is a mount point."""

    target = Path(os.path.realpath(Path(path).expanduser()))

    if mounts is None:
        mounts = list_mounts()

    return any(
        Path(os.path.realpath(mount.mount_point)) == target
        for mount in mounts
    )


def scan_mount(path: str) -> MountScanResult:
    """
    Find processes accessing the filesystem containing the path.

    Uses fuser -vmM to inspect the entire mounted filesystem.
    """

    if not shutil.which("fuser"):
        raise RuntimeError(
            "fuser is not installed. Install it using: "
            "sudo apt install psmisc"
        )

    mount = find_mount_for_path(path)

    command = [
        "fuser",
        "-v",
        "-m",
        "-M",
        str(mount.mount_point),
    ]

    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        check=False,
        timeout=15,
    )

    if result.returncode not in (0, 1):
        raise RuntimeError(
            f"fuser failed: {result.stderr.strip()}"
        )

    detected = parse_fuser_output(
        verbose_output=result.stderr,
        pid_output=result.stdout,
    )

    processes = []

    for pid, codes in detected.items():
        info = get_process_info(pid)

        if info is None:
            continue

        from .scanner import ACCESS_TYPES

        access = [
            ACCESS_TYPES.get(code, f"Unknown ({code})")
            for code in sorted(codes)
        ]

        processes.append(
            BusyProcess(info=info, access=access)
        )

    return MountScanResult(
        mount=mount,
        processes=sorted(
            processes,
            key=lambda item: item.info.pid,
        ),
    )
