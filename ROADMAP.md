# BusyScope — Roadmap

This roadmap describes released milestones, planned improvements and possible future directions for BusyScope.

Priorities may change based on user feedback, technical constraints and contributor availability.

## Released

### v0.1.1 — Original release

- [x] GTK4 desktop application.
- [x] File process inspection.
- [x] Mounted filesystem inspection.
- [x] Nautilus context-menu integration.
- [x] Process information display.
- [x] Graceful process termination.
- [x] Force termination with confirmation.
- [x] PID reuse protection using Linux pidfds.
- [x] Debian package.
- [x] Desktop launcher and application icons.
- [x] GitHub Actions CI.

### v0.2.0 — BusyScope rebrand and packaging

- [x] Renamed Nautilus Busy Inspector to BusyScope.
- [x] Introduced application identity `io.github.busyscope.App`.
- [x] Updated Python package, executable and Nautilus extension.
- [x] Added application icons and desktop integration.
- [x] Added transitional Debian package for existing users.
- [x] Published Ubuntu PPA package.
- [x] Improved installation and troubleshooting documentation.
- [x] Added contributor and community files.

## Planned

### v0.3.0 — Usability and diagnostics

- [ ] Process search and filtering.
- [ ] Improved process details and inspection.
- [ ] Better handling of inaccessible files and mountpoints.
- [ ] Improved error messages and diagnostics.
- [ ] Accessibility and usability improvements.
- [ ] Expand process scanning and termination test coverage.
- [ ] Improve automated package validation.

### Nautilus integration

- [ ] Further compatibility testing across supported Nautilus versions.
- [ ] Improve extension diagnostics and troubleshooting documentation.

### Packaging and compatibility

- [ ] Automated installation and uninstallation testing.
- [ ] Test on additional Ubuntu releases.
- [ ] Improve Debian packaging validation.

## Future possibilities

- [ ] Process monitoring and automatic refresh.
- [ ] Export process inspection reports.
- [ ] Additional desktop environment support.

## Suggest an improvement

Have an idea or found a problem?

Open a GitHub issue:

https://github.com/Aditya-00001/BusyScope/issues
