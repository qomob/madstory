# Security Policy

## Supported Versions

| Version | Supported |
|---------|-----------|
| 3.8.x   | Yes       |
| < 3.8   | No        |

## Reporting a Vulnerability

MadStory contains static prompt definitions, JSON lookup data, an HTML preview template, and verification tests. It does not include a network server or execute remote binaries.

If you discover a security concern (for example, prompt-injection risks, unsafe template HTML/JS issues, or accidentally committed credentials):

- **Do not** post secrets, API tokens, or private user materials in public issues or pull requests.
- Report privately using GitHub Security Advisories for `qomob/madstory` when enabled, or open a minimal issue without sensitive payloads requesting a private maintainer review channel.
