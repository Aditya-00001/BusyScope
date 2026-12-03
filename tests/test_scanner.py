
from busy_inspector.scanner import parse_fuser_output


def test_parse_separate_stdout_and_stderr():
    stdout = "23021"

    stderr = """
                     USER        PID ACCESS COMMAND
    /tmp/busy-test.txt:  aditya    f.... tail
    """

    result = parse_fuser_output(stderr, stdout)

    assert result == {23021: {"f"}}


def test_parse_multiple_pids_without_pid_in_verbose_rows():
    stdout = "23021 23022"

    stderr = """
                     USER        PID ACCESS COMMAND
    /tmp/example: aditya f.... tail
    /tmp/example: aditya ..c.. bash
    """

    result = parse_fuser_output(stderr, stdout)

    assert result == {
        23021: {"f"},
        23022: {"c"},
    }


def test_parse_verbose_row_with_pid():
    output = """
    /tmp/example: aditya 1234 f.... python
    """

    result = parse_fuser_output(output)

    assert result == {1234: {"f"}}



def test_parse_pid_and_access_on_separate_lines():
    stdout = "30067"

    stderr = """
                     USER        PID ACCESS COMMAND
    /tmp/example.txt:
                     aditya    f.... python3
    """

    result = parse_fuser_output(stderr, stdout)

    assert result == {30067: {"f"}}



def test_parser_ignores_kernel_mount_row():
    stdout = "12345"

    stderr = """
                     USER        PID ACCESS COMMAND
    /tmp:
                     root     kernel mount /tmp
                     aditya   f.... python3
    """

    result = parse_fuser_output(stderr, stdout)

    assert result == {12345: {"f"}}
