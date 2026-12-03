
import subprocess
import sys
import time

import pytest

from busy_inspector.process_info import get_process_info
from busy_inspector.process_controller import (
    terminate_process,
    ProcessIdentityChanged,
)


def start_child():
    return subprocess.Popen(
        [sys.executable, "-c", "import time; time.sleep(60)"]
    )


def test_graceful_termination():
    process = start_child()

    try:
        info = get_process_info(process.pid)
        assert info is not None

        terminate_process(
            process.pid,
            info.start_time_ticks,
        )

        assert process.wait(timeout=5) < 0

    finally:
        if process.poll() is None:
            process.kill()
            process.wait()


def test_force_termination():
    process = start_child()

    try:
        info = get_process_info(process.pid)
        assert info is not None

        terminate_process(
            process.pid,
            info.start_time_ticks,
            force=True,
        )

        assert process.wait(timeout=5) < 0

    finally:
        if process.poll() is None:
            process.kill()
            process.wait()


def test_pid_identity_mismatch():
    process = start_child()

    try:
        info = get_process_info(process.pid)
        assert info is not None

        with pytest.raises(ProcessIdentityChanged):
            terminate_process(
                process.pid,
                info.start_time_ticks + 1,
            )

        # The process must still be alive.
        assert process.poll() is None

    finally:
        process.terminate()
        process.wait(timeout=5)
