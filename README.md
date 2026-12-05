# BusyScope

<p align="center">
  <strong>See what's keeping your files busy.</strong>
</p>

<p align="center">
  <a href="docs/nautilus-troubleshooting.md">Troubleshooting</a> ·
  <a href="ROADMAP.md">Roadmap</a> ·
  <a href="CONTRIBUTING.md">Contributing</a> ·
  <a href="CODE_OF_CONDUCT.md">Code of Conduct</a>
</p>

<p align="center">
  <a href="https://github.com/Aditya-00001/BusyScope/releases/latest">
    <img src="https://img.shields.io/github/v/release/Aditya-00001/BusyScope?label=latest%20release" alt="Latest Release">
  </a>
  <a href="https://github.com/Aditya-00001/BusyScope/blob/main/LICENSE">
    <img src="https://img.shields.io/badge/license-GPL--3.0-blue.svg" alt="GPL-3.0 License">
  </a>
  <a href="https://github.com/Aditya-00001/BusyScope">
    <img src="https://img.shields.io/github/stars/Aditya-00001/BusyScope" alt="GitHub Stars">
  </a>
  <a href="https://github.com/Aditya-00001/BusyScope/actions/workflows/ci.yml">
    <img src="https://github.com/Aditya-00001/BusyScope/actions/workflows/ci.yml/badge.svg" alt="CI">
  </a>
</p>

BusyScope is a lightweight GTK4 desktop utility for Ubuntu and Linux that helps identify processes holding files and mounted filesystems busy.

Integrated with GNOME Files (Nautilus), BusyScope lets you inspect a selected file or its containing filesystem directly from the file manager's right-click context menu.

## Download and installation

**Latest release: BusyScope 0.2.0**

The recommended installation method on Ubuntu 26.04 (Resolute) is through the official BusyScope PPA.

### Install using the PPA

```bash
sudo add-apt-repository ppa:adityan-01/busyscope
sudo apt update
sudo apt install busyscope
```

Launch BusyScope:

```bash
busyscope
```

PPA: https://launchpad.net/~adityan-01/+archive/ubuntu/busyscope

### Install from a Debian package

Download the main BusyScope package from the [GitHub Releases page](https://github.com/Aditya-00001/BusyScope/releases).

Install it using:

```bash
sudo apt install ./busyscope_0.2.0-1_all.deb
```

The package manager resolves the declared runtime dependencies automatically.

Existing users upgrading from Nautilus Busy Inspector can also download the transitional package from the release assets and install both packages together:

```bash
sudo apt install ./busyscope_0.2.0-1_all.deb \
    ./nautilus-busy-inspector_0.2.0-1_all.deb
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

### BusyScope main window

![BusyScope showing detected processes and process details](docs/screenshots/main-window.png)

### Nautilus selected-file integration

![BusyScope selected-file context menu in Nautilus](docs/screenshots/nautilus-file-context-menu.png)

### Nautilus filesystem integration

![BusyScope filesystem context menu in Nautilus](docs/screenshots/nautilus-filesystem-context-menu.png)

## Usage

### Launch the application

```bash
busyscope
```

### Inspect a file or directory

```bash
busyscope /path/to/file
```

The application scans the supplied path and displays processes associated with it.

### Inspect using Nautilus

BusyScope integrates with GNOME Files through Nautilus Python extensions.

**Inspect a selected file**

1. Open GNOME Files.
2. Right-click a file.
3. Select **Inspect selected file with BusyScope**.

**Inspect the containing filesystem**

1. Open a directory.
2. Right-click an empty area in the directory.
3. Select **Inspect containing filesystem with BusyScope**.

## Process management and safety

BusyScope distinguishes between identifying a process and terminating it.

- Graceful termination requests that a process exit normally.
- Force termination is available after confirmation when graceful termination is insufficient.
- Process identity checks help protect against PID reuse.

**Important:** Terminating processes can cause data loss, interrupt applications, or affect system services. Carefully inspect process details before terminating anything. Avoid terminating unfamiliar system processes.

## Dependencies

The Debian package declares these runtime dependencies:

- Python 3
- PyGObject (`python3-gi`)
- GTK4 introspection bindings (`gir1.2-gtk-4.0`)
- `psmisc` (provides `fuser`)

The following packages are recommended for Nautilus integration:

- `nautilus`
- `python3-nautilus`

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
BusyScope/
├── .github/
│   └── workflows/
├── data/
│   └── io.github.busyscope.App.desktop
├── debian/
│   ├── busyscope.1
│   ├── changelog
│   ├── control
│   ├── copyright
│   ├── docs
│   ├── busyscope.install
│   └── rules
├── docs/
│   └── screenshots/
├── icons/
│   └── hicolor/
├── nautilus_extension/
│   └── busyscope_extension.py
├── scripts/
│   └── busyscope
├── src/
│   └── busyscope/
│       ├── mount_detector.py
│       ├── process_controller.py
│       ├── process_info.py
│       ├── scanner.py
│       └── ui/
├── tests/
├── pytest.ini
├── LICENSE
└── README.md
```

## Development setup

### Requirements

- Ubuntu or another Linux distribution
- Python 3
- GTK4 runtime and introspection bindings
- PyGObject
- `psmisc`
- Nautilus Python bindings (for testing Nautilus integration)

### Clone the repository

```bash
git clone https://github.com/Aditya-00001/BusyScope.git
cd BusyScope
```

### Set up a development environment

```bash
python3 -m venv --system-site-packages .venv
source .venv/bin/activate

pip install pytest
```

The `--system-site-packages` option allows the virtual environment to access Ubuntu's installed PyGObject bindings.

### Run the application from source

```bash
PYTHONPATH=src python -m busyscope.ui.application
```

Inspect a file:

```bash
PYTHONPATH=src python -m busyscope.ui.application /path/to/file
```

### Run tests

The repository includes a `pytest.ini` configuration, so the following command works directly from the project root:

```bash
python -m pytest -v
```

## Nautilus troubleshooting

### Context menu entries are not visible

First, verify that the Nautilus Python integration is installed:

```bash
dpkg -l | grep python3-nautilus
```

Verify that the BusyScope extension exists:

```bash
ls -l /usr/share/nautilus-python/extensions/busyscope_extension.py
```

Restart Nautilus so it reloads its extensions:

```bash
nautilus -q
nautilus
```

For detailed diagnostics, package verification, and extension-loading guidance, see the [Nautilus Integration Troubleshooting Guide](docs/nautilus-troubleshooting.md).

### Running Nautilus from a Python virtual environment

When launching Nautilus from a terminal with an active Python virtual environment, the virtual environment's `bin` directory can interfere with Nautilus's embedded Python initialization.

Try launching Nautilus with a clean system PATH:

```bash
nautilus -q

env PATH=/usr/bin:/bin nautilus
```

This ensures that Nautilus uses the system environment when loading its Python extensions.

### Extension changes are not reflected

Nautilus loads Python extensions into its running process. After installing, removing, or modifying an extension, restart Nautilus:

```bash
nautilus -q
nautilus
```

## Debian package development

The project uses Debian packaging files under `debian/`.

Install the packaging tools:

```bash
sudo apt update
sudo apt install devscripts debhelper
```

Build a binary package with:

```bash
debuild -us -uc -b
```

The generated Debian packages are placed in the parent directory.

Install the main application package using its generated filename:

```bash
sudo apt install ../busyscope_*_all.deb
```

## Uninstallation

Remove BusyScope:

```bash
sudo apt purge busyscope
```

Optionally remove unused dependencies:

```bash
sudo apt autoremove
```

Removing the package also removes its system-installed Nautilus extension and application integration files.

If Nautilus is still running, restart it to unload the extension:

```bash
nautilus -q
```

## Contributing

Contributions, bug reports, and feature suggestions are welcome!

Before contributing, please read:

- [Contributing Guidelines](CONTRIBUTING.md)
- [Code of Conduct](CODE_OF_CONDUCT.md)
- [Project Roadmap](ROADMAP.md)

Report bugs or suggest improvements through [GitHub Issues](https://github.com/Aditya-00001/BusyScope/issues).

For code contributions, fork the repository, create a feature branch, run the tests, and submit a pull request.

All contributions are distributed under the project's GPL-3.0-or-later license.

## License

BusyScope is licensed under the **GNU General Public License v3.0 or later (GPL-3.0-or-later)**.

See [LICENSE](LICENSE) for the complete license text.

---

<p align="center">
  <strong>BusyScope</strong><br>
  Understand what's keeping your files busy.
</p>
