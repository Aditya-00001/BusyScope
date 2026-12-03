
import subprocess
import sys
import time

from busy_inspector.scanner import scan_path


def test_real_process_detection(tmp_path):
    test_file = tmp_path / "locked-file.txt"
    test_file.write_text("Busy Inspector integration test")

    script = """
import sys
import time

f = open(sys.argv[1], "r")
print("READY", flush=True)
time.sleep(30)
"""

    process = subprocess.Popen(
        [sys.executable, "-c", script, str(test_file)],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )

    try:
        # Wait until the child confirms that its file is open.
        assert process.stdout.readline().strip() == "READY"

        # Inspect fuser directly.
        raw = subprocess.run(
            ["fuser", "-v", str(test_file)],
            capture_output=True,
            text=True,
            timeout=5,
        )

        print("\n--- FUSER DEBUG ---")
        print("Return code:", raw.returncode)
        print("STDOUT:", repr(raw.stdout))
        print("STDERR:", repr(raw.stderr))

        # Run our application scanner.
        results = scan_path(str(test_file))

        print("\n--- SCANNER DEBUG ---")
        print("Detected processes:", len(results))

        for item in results:
            print(item)

        detected_pids = {
            item.info.pid for item in results
        }

        assert process.pid in detected_pids, (
            f"Expected PID {process.pid}, "
            f"but detected {detected_pids}"
        )

    finally:
        process.terminate()
        process.wait(timeout=5)
