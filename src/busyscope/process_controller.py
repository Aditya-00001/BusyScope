
import os
import signal

from .process_info import get_process_start_time


class ProcessControllerError(Exception):
    """Base exception for process-control errors."""


class ProcessNotFound(ProcessControllerError):
    pass


class ProcessIdentityChanged(ProcessControllerError):
    pass


class ProcessControlUnavailable(ProcessControllerError):
    pass


def terminate_process(
    pid: int,
    expected_start_time_ticks: int,
    force: bool = False,
) -> None:
    """
    Safely signal a process using a Linux pidfd.

    The expected start time must come from the original scan.
    This prevents accidentally signalling a different process
    after PID reuse.

    force=False: SIGTERM
    force=True:  SIGKILL
    """

    if not hasattr(os, "pidfd_open"):
        raise ProcessControlUnavailable(
            "This Python installation does not support pidfd_open"
        )

    if not hasattr(signal, "pidfd_send_signal"):
        raise ProcessControlUnavailable(
            "This Python installation does not support "
            "pidfd_send_signal"
        )

    sig = signal.SIGKILL if force else signal.SIGTERM

    try:
        pidfd = os.pidfd_open(pid, 0)
    except ProcessLookupError as exc:
        raise ProcessNotFound(
            f"Process {pid} no longer exists"
        ) from exc
    except PermissionError as exc:
        raise ProcessControllerError(
            f"Cannot inspect process {pid}: permission denied"
        ) from exc

    try:
        try:
            actual_start_time = get_process_start_time(pid)
        except (FileNotFoundError, ProcessLookupError) as exc:
            raise ProcessNotFound(
                f"Process {pid} exited during verification"
            ) from exc

        if actual_start_time != expected_start_time_ticks:
            raise ProcessIdentityChanged(
                f"PID {pid} now belongs to a different process"
            )

        try:
            signal.pidfd_send_signal(pidfd, sig)
        except ProcessLookupError as exc:
            raise ProcessNotFound(
                f"Process {pid} exited before receiving the signal"
            ) from exc
        except PermissionError as exc:
            raise ProcessControllerError(
                f"Permission denied while signalling PID {pid}"
            ) from exc

    finally:
        os.close(pidfd)
