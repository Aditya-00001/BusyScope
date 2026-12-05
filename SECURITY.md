# Security Policy

## Supported Versions

Security fixes are prioritized for the latest stable release of BusyScope.

| Version | Security support |
|---|---|
| Latest stable release | Supported |
| Older releases | Not guaranteed |

Users are encouraged to upgrade to the latest stable release to receive security fixes and improvements.

## Reporting a Vulnerability

Please do not report security vulnerabilities through public GitHub issues.

If you discover a potential security vulnerability in BusyScope, report it privately using GitHub's private vulnerability reporting feature:

1. Open the BusyScope repository on GitHub.
2. Navigate to the **Security** tab.
3. Select **Report a vulnerability**.
4. Provide the vulnerability details.

Private vulnerability reporting must be enabled in the repository's GitHub security settings for this option to be available.

If private reporting is unavailable, contact the project maintainer through the contact information available on the GitHub repository.

When reporting a vulnerability, please include:

- A description of the vulnerability.
- The affected BusyScope version.
- The affected component or functionality.
- Steps to reproduce the issue.
- Potential security impact.
- Any suggested mitigation, if available.

Please avoid including sensitive personal information or credentials in reports.

## Response Process

The project maintainer will:

1. Review the report and assess its validity and potential impact.
2. Communicate with the reporter when additional information is required.
3. Work on an appropriate fix or mitigation.
4. Prepare a release containing the security fix when appropriate.
5. Publish relevant security information after coordinating responsible disclosure.

Response and resolution times may vary depending on the severity and complexity of the issue.

## Security Considerations

BusyScope interacts with Linux processes and filesystem resources.

In particular:

- Process termination must require explicit user confirmation.
- PID identity checks and Linux pidfd-based protections must be preserved.
- The application should avoid signaling an unrelated process when a PID is reused.
- Force termination should remain an explicit user action.
- Errors involving inaccessible files, processes and mountpoints should be handled safely.

Contributions affecting process detection, process signaling, filesystem inspection or privilege boundaries should receive particular security scrutiny.

## Responsible Disclosure

Please allow the maintainer reasonable time to investigate and address a reported vulnerability before publicly disclosing it.

We appreciate responsible security research and contributions that help make BusyScope safer.

## Scope

This policy applies to the BusyScope application, its Nautilus integration, and the project's officially maintained packaging and distribution files.
