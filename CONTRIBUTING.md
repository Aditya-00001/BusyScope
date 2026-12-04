
# Contributing to Nautilus Busy Inspector

Thank you for your interest in contributing!

Bug reports, feature suggestions, documentation improvements and code contributions are welcome.

## Getting started

1. Fork the repository.
2. Clone your fork:

   ```bash
   git clone https://github.com/Aditya-00001/nautilus-busy-inspector.git
   cd nautilus-busy-inspector
   ```

3. Create a development environment:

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

2. Make your changes.
3. Run the test suite:

   ```bash
   PYTHONPATH=src pytest -v
   ```

4. Compile-check the Python source:

   ```bash
   python -m compileall -q src nautilus_extension
   ```

5. Check your changes:

   ```bash
   git diff --check
   ```

6. Commit your changes and push your branch.
7. Open a pull request against `main`.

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
- Ubuntu/Linux version
- Python version
- Nautilus version, if relevant
- Steps to reproduce
- Expected and actual behavior
- Relevant error messages

Do not include passwords, private data or sensitive process information.

## Proposing features

Open a feature request or discussion before implementing substantial changes.

## Code quality

- Keep changes focused and maintainable.
- Add tests for new functionality where practical.
- Preserve existing process-safety protections.
- Avoid terminating processes without explicit user confirmation.
- Document significant behavior changes.

## License

By contributing, you agree that your contributions will be distributed under the project's GPL-3.0-or-later license.
