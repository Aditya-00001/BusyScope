# Contributing to BusyScope

Thank you for your interest in contributing to BusyScope!

Bug reports, feature suggestions, documentation improvements and code contributions are welcome.

## Before contributing

- Check existing issues and pull requests to avoid duplicate work.
- For substantial changes, open a feature request or discussion first.
- Keep changes focused and explain the reasoning behind them.

## Getting started

1. Fork the repository.
2. Clone your fork:

   ```bash
   git clone https://github.com/Aditya-00001/BusyScope.git
   cd BusyScope
   ```

3. Install the system dependencies required for development:

   ```bash
   sudo apt update
   sudo apt install python3 python3-venv python3-gi \
       gir1.2-gtk-4.0 python3-nautilus psmisc
   ```

4. Create and activate a virtual environment:

   ```bash
   python3 -m venv --system-site-packages .venv
   source .venv/bin/activate
   pip install pytest
   ```

## Development workflow

1. Create a feature branch:

   ```bash
   git checkout -b feature/your-feature
   ```

   For bug fixes, you can use:

   ```bash
   git checkout -b fix/your-fix
   ```

2. Make your changes.
3. Run the test suite:

   ```bash
   python -m pytest -v
   ```

4. Compile-check Python source:

   ```bash
   python -m compileall -q src nautilus_extension
   ```

5. Check for whitespace errors:

   ```bash
   git diff --check
   ```

6. Test the GTK4 application or Nautilus integration manually when relevant.
7. Commit your changes and push your branch.
8. Open a pull request against `main`.

## Commit messages

Use clear, descriptive commit messages.

Examples:

- `feat: add process filtering`
- `fix: handle inaccessible mountpoints`
- `docs: improve installation instructions`
- `test: add scanner edge cases`
- `ci: improve package validation`

## Reporting bugs

Use the GitHub bug report template.

Include:
- BusyScope version and installation method
- Linux distribution and version
- Python version, if known
- Nautilus version, if relevant
- Steps to reproduce
- Expected and actual behavior
- Relevant error messages or logs

Remove passwords, private paths, and sensitive process information before sharing logs.

## Proposing features

Use the GitHub feature request template. Discuss substantial changes before beginning implementation.

## Code quality and safety

- Keep changes focused, readable and maintainable.
- Add or update tests for new functionality where practical.
- Preserve existing process-safety protections.
- Never terminate a process without explicit user confirmation.
- Preserve PID identity checks and pidfd-based protections.
- Handle inaccessible files, processes and mountpoints safely.
- Document significant behavior changes.

## License

By contributing, you agree that your contributions will be distributed under the project's GPL-3.0-or-later license.
