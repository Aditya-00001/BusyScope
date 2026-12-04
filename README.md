# Nautilus Busy Inspector

<p align="center">
  <strong>Find out what's keeping your files and filesystems busy.</strong>
</p>

<p align="center">
  <a href="https://github.com/Aditya-00001/nautilus-busy-inspector/releases/latest">
    <img src="https://img.shields.io/github/v/release/Aditya-00001/nautilus-busy-inspector?label=latest%20release" alt="Latest Release">
  </a>
  <a href="https://github.com/Aditya-00001/nautilus-busy-inspector/blob/main/LICENSE">
    <img src="https://img.shields.io/badge/license-GPL--3.0-blue.svg" alt="GPL-3.0 License">
  </a>
  <a href="https://github.com/Aditya-00001/nautilus-busy-inspector">
    <img src="https://img.shields.io/github/stars/Aditya-00001/nautilus-busy-inspector" alt="GitHub Stars">
  </a>
  <a href="https://github.com/Aditya-00001/nautilus-busy-inspector/actions/workflows/ci.yml">
  <img src="https://github.com/Aditya-00001/nautilus-busy-inspector/actions/workflows/ci.yml/badge.svg" alt="CI">
</a>
</p>

Nautilus Busy Inspector is a lightweight GTK4 desktop utility for Ubuntu and Linux that identifies processes holding files or mounted filesystems busy.

It integrates with GNOME Files (Nautilus), allowing you to inspect a selected file or its containing filesystem directly from the right-click context menu.

## Download

**Latest stable release: [v0.1.1](https://github.com/Aditya-00001/nautilus-busy-inspector/releases/tag/v0.1.1)**

[**Download the Ubuntu Debian package (.deb)**](https://github.com/Aditya-00001/nautilus-busy-inspector/releases/download/v0.1.1/nautilus-busy-inspector_0.1.1-1_all.deb)

Install:

```bash
sudo apt install ./nautilus-busy-inspector_0.1.1-1_all.deb
```

## Features

- **File inspection:** Identify processes currently accessing a selected file.
- **Filesystem inspection:** Find processes using a mounted filesystem.
- **Nautilus integration:** Inspect files and filesystems directly from right-click menus.
- **Process information:** View PID, process name, user, memory usage, access type, start time and command.
- **Safe termination:** Request graceful process termination.
- **Force termination:** Forcefully terminate a process after confirmation.
- **PID reuse protection:** Use Linux pidfds and process identity checks to reduce the risk of signaling the wrong process.
- **GTK4 interface:** Native desktop application built with GTK4 and PyGObject.

## Screenshots

### Main application

![Nautilus Busy Inspector main window](docs/screenshots/main-window.png)

## Installation

### Debian package

Download the latest `.deb` package from the [GitHub Releases page](https://github.com/Aditya-00001/nautilus-busy-inspector/releases).

Install it using:

```bash
sudo apt install ./nautilus-busy-inspector_0.1.1-1_all.deb
```

### Dependencies

The Debian package declares these runtime dependencies:

- Python 3
- PyGObject (`python3-gi`)
- GTK4 introspection bindings (`gir1.2-gtk-4.0`)
- `psmisc` (provides `fuser`)

Nautilus and `python3-nautilus` are recommended for file-manager integration.

## Usage

### Launch the application

```bash
busy-inspector
```

### Inspect a file

```bash
busy-inspector /path/to/file
```

The application automatically scans the supplied path.

### Nautilus context menu

Right-click a file and select:

**Inspect selected file with Busy Inspector**

To inspect the containing filesystem, right-click an empty area in a directory and select:

**Inspect containing filesystem with Busy Inspector**

## Process management and safety

Busy Inspector distinguishes between identifying a process and terminating it.

- Graceful termination requests that a process exit normally.
- Force termination is available after confirmation when graceful termination is insufficient.
- Process identity checks help protect against PID reuse.

**Important:** Terminating processes can cause data loss, interrupt applications, or affect system services. Inspect the process details carefully before terminating it. Avoid terminating unfamiliar system processes.

## Technology stack

| Component | Technology |
|---|---|
| Programming language | Python |
| Desktop interface | GTK4 |
| Python GUI bindings | PyGObject |
| File manager integration | Nautilus Python extension |
| Process detection | `fuser` from psmisc |
| Process information | Linux `/proc` filesystem |
| Safe process signaling | Linux pidfds |
| Packaging | Debian packaging tools |

## Project structure

```text
nautilus-busy-inspector/
├── .github/
│   └── workflows/
├── data/
│   └── io.github.busyinspector.App.desktop
├── debian/
│   ├── busy-inspector.1
│   ├── changelog
│   ├── control
│   ├── copyright
│   ├── docs
│   ├── install
│   └── rules
├── docs/
│   └── screenshots/
│       └── main-window.png
├── icons/
│   └── hicolor/
│       ├── scalable/apps/
│       └── symbolic/apps/
├── nautilus_extension/
│   └── busy_inspector_extension.py
├── scripts/
│   └── busy-inspector
├── src/
│   └── busy_inspector/
│       ├── mount_detector.py
│       ├── process_controller.py
│       ├── process_info.py
│       ├── scanner.py
│       └── ui/
├── tests/
├── LICENSE
└── README.md
```

## Development setup

### Requirements

- Ubuntu or another Linux distribution
- Python 3
- GTK4 development/runtime bindings
- PyGObject
- `psmisc`
- Nautilus Python bindings (for testing Nautilus integration)

### Set up a development environment

```bash
git clone https://github.com/Aditya-00001/nautilus-busy-inspector.git
cd nautilus-busy-inspector

python3 -m venv --system-site-packages .venv
source .venv/bin/activate

pip install pytest
```

The system-site-packages option allows the virtual environment to access Ubuntu's installed PyGObject bindings.

### Run the application

```bash
PYTHONPATH=src python -m busy_inspector.ui.application
```

Inspect a file:

```bash
PYTHONPATH=src python -m busy_inspector.ui.application /path/to/file
```

### Run tests

```bash
PYTHONPATH=src pytest -v
```

## Debian package development

The project uses Debian packaging files under `debian/`.

Build a binary package with:

```bash
debuild -us -uc -b
```

The resulting `.deb` package can be installed with `apt`.

## Uninstallation

Remove the application and its packaged Nautilus integration:

```bash
sudo apt remove nautilus-busy-inspector
```

To remove the package configuration as well:

```bash
sudo apt purge nautilus-busy-inspector
```

Optionally remove unused dependencies:

```bash
sudo apt autoremove
```

Removing the package also removes its system-installed Nautilus extension and context-menu entries.

## License

This project is licensed under the **GNU General Public License v3.0 or later (GPL-3.0-or-later)**.

See [LICENSE](LICENSE) for the complete license text.

## Contributing

Contributions, bug reports, and feature suggestions are welcome!

Before contributing, please read:

- [Contributing Guidelines](CONTRIBUTING.md)
- [Code of Conduct](CODE_OF_CONDUCT.md)
- [Project Roadmap](ROADMAP.md)

You can report bugs or suggest improvements through [GitHub Issues](https://github.com/Aditya-00001/nautilus-busy-inspector/issues).

For code contributions, fork the repository, create a feature branch, run the tests, and submit a pull request.

All contributions are distributed under the project's GPL-3.0-or-later license.

---

**Nautilus Busy Inspector** — understand what's keeping your files busy.