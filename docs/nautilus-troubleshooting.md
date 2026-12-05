# Nautilus Integration Troubleshooting

This guide covers common issues with BusyScope's GNOME Files (Nautilus) Python extension.

## 1. How the integration works

BusyScope integrates with Nautilus through a Python extension installed at:

```text
/usr/share/nautilus-python/extensions/busyscope_extension.py
```

The extension provides two context-menu actions:

- **Inspect selected file with BusyScope**
- **Inspect containing filesystem with BusyScope**

Nautilus discovers and loads Python extensions when it starts. Consequently, installing or removing an extension does not automatically update an already-running Nautilus process.

## 2. Check required packages

Verify that the Nautilus Python bindings are installed:

```bash
dpkg -l | grep python3-nautilus
```

Check the Nautilus introspection typelib:

```bash
dpkg -l | grep gir1.2-nautilus
```

For the Nautilus 50.2.2 environment tested during BusyScope development, the typelib package was `gir1.2-nautilus-4.1`.

Install the integration dependencies if necessary:

```bash
sudo apt install nautilus python3-nautilus
```

## 3. Verify the BusyScope extension

Check whether the packaged extension exists:

```bash
ls -l /usr/share/nautilus-python/extensions/busyscope_extension.py
```

Verify that the system Python can import the Nautilus bindings:

```bash
/usr/bin/python3 -c "
import gi
gi.require_version('Nautilus', '4.1')
from gi.repository import Nautilus, GObject
print('Nautilus Python bindings: OK')
"
```

The extension must request a Nautilus typelib version available on the system.

## 4. Restart Nautilus

Nautilus loads Python extensions into its running process.

After installing, upgrading, removing, or modifying BusyScope's extension, restart Nautilus:

```bash
nautilus -q
nautilus
```

If Nautilus is already running, simply opening another Nautilus window may not reload the extension.

## 5. Python virtual environment interference

When Nautilus is launched from a terminal with an active Python virtual environment, the virtual environment's `bin` directory can interfere with Nautilus's embedded Python initialization.

This was observed during BusyScope testing even after unsetting Python-related environment variables.

If the BusyScope context-menu entries are missing, try launching Nautilus with a clean system PATH:

```bash
nautilus -q

env PATH=/usr/bin:/bin nautilus
```

This removes the virtual environment's executable directory from the PATH used to launch Nautilus.

The workaround is intended for terminal-launched Nautilus sessions where the virtual environment causes extension-loading problems.

## 6. Enable Nautilus Python debug logging

If the extension still does not load, enable Nautilus Python debug logging:

```bash
nautilus -q

env PATH=/usr/bin:/bin \
    NAUTILUS_PYTHON_DEBUG=misc \
    nautilus
```

Look for messages similar to:

```text
nautilus_python_load_dir: entered dirname=/usr/share/nautilus-python/extensions
nautilus_python_load_file: entered filename=busyscope_extension
nautilus-python:Loaded python modules
```

These messages indicate that Nautilus discovered and loaded the BusyScope extension.

You may also see calls to:

```text
nautilus_python_object_get_file_items
nautilus_python_object_get_background_items
```

These indicate that Nautilus is invoking the extension's context-menu provider methods.

## 7. Verify package removal

To check whether the BusyScope extension was removed by uninstalling the package:

```bash
if [ -e /usr/share/nautilus-python/extensions/busyscope_extension.py ]; then
    echo "Extension file still exists"
else
    echo "Extension file successfully removed"
fi
```

Check the package status:

```bash
dpkg-query -W -f='${Status}\n' busyscope 2>/dev/null \
    || echo "BusyScope package is not installed"
```

After purging BusyScope, restart Nautilus:

```bash
nautilus -q
nautilus
```

The context-menu entries should disappear after the running Nautilus process exits and restarts without the extension.

## 8. Reporting integration issues

If the problem persists, include the following information when opening a GitHub issue:

- Ubuntu version
- Nautilus version
- Python version
- `python3-nautilus` package version
- Whether the extension file exists
- Output from the Nautilus Python debug log
- Steps to reproduce the issue

Avoid including sensitive process information or private system details.

Report issues at:

https://github.com/Aditya-00001/BusyScope/issues
