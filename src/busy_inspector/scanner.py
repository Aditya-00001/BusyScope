
import re
import shutil
import subprocess

from dataclasses import dataclass
from pathlib import Path

from .process_info import ProcessInfo, get_process_info


ACCESS_TYPES = {
    "c": "Current working directory",
    "e": "Executable",
    "f": "Open file",
    "F": "Open file for writing",
    "r": "Root directory",
    "m": "Memory-mapped file",
}


@dataclass
class BusyProcess:
    info: ProcessInfo
    access: list[str]




def parse_fuser_output(
    verbose_output: str,
    pid_output: str = "",
) -> dict[int, set[str]]:
    """
    Parse fuser output across different Linux output formats.

    Supports:
    1. PID in stdout, access information in stderr.
    2. PID and access information on the same line.
    3. PID on stdout, access information on a separate line.
    """

    processes: dict[int, set[str]] = {}

    pids = [
        int(token)
        for token in pid_output.split()
        if token.isdigit()
    ]

    pid_index = 0

    for line in verbose_output.splitlines():
        tokens = line.split()

        if not tokens:
            continue

        # fuser access codes are five characters, such as:
        # f...., F...., ..c..
        access_index = None

        for index, token in enumerate(tokens):
            if (
                len(token) == 5
                and all(char == "." or char.isalpha() for char in token)
                and any(char.isalpha() for char in token)
            ):
                access_index = index
                break

        if access_index is None:
            continue

        access_code = tokens[access_index]

        # Check whether this row already contains its PID.
        row_pid = None

        for token in reversed(tokens[:access_index]):
            if token.isdigit():
                row_pid = int(token)
                break

        # If PID is on stdout, associate it with this access row.
        if row_pid is None:
            if pid_index >= len(pids):
                continue

            row_pid = pids[pid_index]
            pid_index += 1

        codes = {
            char for char in access_code
            if char != "."
        }

        processes.setdefault(row_pid, set()).update(codes)

    return processes




def scan_path(path: str, mounted: bool = False) -> list[BusyProcess]:
    """
    Find processes accessing a file or mounted filesystem.

    mounted=True enables filesystem-wide inspection.
    """

    if not shutil.which("fuser"):
        raise RuntimeError(
            "fuser is not installed. Install it using: "
            "sudo apt install psmisc"
        )

    target = Path(path).expanduser()

    if not target.exists():
        raise FileNotFoundError(f"Path does not exist: {target}")

    if mounted and not target.is_dir():
        raise ValueError("Filesystem inspection requires a directory")

    command = ["fuser", "-v"]

    if mounted:
        command.extend(["-m", "-M"])

    command.append(str(target))

    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        check=False,
        timeout=10,
    )

    if result.returncode not in (0, 1):
        raise RuntimeError(
            f"fuser failed: {result.stderr.strip()}"
        )

    detected = parse_fuser_output(
        verbose_output=result.stderr,
        pid_output=result.stdout,
    )

    busy_processes = []

    for pid, codes in detected.items():
        info = get_process_info(pid)

        if info is None:
            continue

        access = [
            ACCESS_TYPES.get(code, f"Unknown ({code})")
            for code in sorted(codes)
        ]

        busy_processes.append(
            BusyProcess(info=info, access=access)
        )

    return sorted(
        busy_processes,
        key=lambda process: process.info.pid
    )
