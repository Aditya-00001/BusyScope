
import os
import pwd
from dataclasses import dataclass
from pathlib import Path


@dataclass
class ProcessInfo:
    pid: int
    name: str
    username: str
    memory_rss_kb: int
    command: str
    start_time_ticks: int
    
    
def get_process_start_time(pid: int) -> int:
    """Read process start time (field 22) from /proc/PID/stat."""

    stat = Path(f"/proc/{pid}/stat").read_text()

    # comm (process name) may contain spaces and parentheses.
    closing_paren = stat.rfind(")")

    if closing_paren == -1:
        raise ValueError("Invalid /proc stat format")

    fields = stat[closing_paren + 1:].split()

    # Remaining fields start at field 3 (state).
    # Field 22 (starttime) is therefore index 19.
    return int(fields[19])


def get_process_info(pid: int) -> ProcessInfo | None:
    """Retrieve metadata for a Linux process."""

    proc_dir = Path(f"/proc/{pid}")

    try:
        status = (proc_dir / "status").read_text()

        fields = {}

        for line in status.splitlines():
            if ":" in line:
                key, value = line.split(":", 1)
                fields[key] = value.strip()

        name = fields.get("Name", "Unknown")

        # VmRSS is reported in kB.
        memory_rss_kb = 0
        for line in status.splitlines():
            if line.startswith("VmRSS:"):
                memory_rss_kb = int(line.split()[1])
                break

        uid = int(fields["Uid"].split()[0])

        try:
            username = pwd.getpwuid(uid).pw_name
        except KeyError:
            username = str(uid)

        raw_command = (proc_dir / "cmdline").read_bytes()
        command = raw_command.replace(b"\0", b" ").decode(
            errors="replace"
        ).strip()

        if not command:
            command = name
        
        start_time_ticks = get_process_start_time(pid)

        return ProcessInfo(
            pid=pid,
            name=name,
            username=username,
            memory_rss_kb=memory_rss_kb,
            command=command,
            start_time_ticks=start_time_ticks,
        )

    except (FileNotFoundError, ProcessLookupError, PermissionError,
            ValueError, KeyError, IndexError, OSError):
        # The process may have exited or become inaccessible.
        return None

