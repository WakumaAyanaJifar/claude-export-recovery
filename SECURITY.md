# Security Policy

## Reporting a vulnerability

Please do not publish exploitable vulnerabilities or private export data in a public issue. Use GitHub's private vulnerability reporting feature if enabled for this repository, or contact the maintainers privately.

## Sensitive data

Claude export manifests may contain temporary download URLs. Treat them as secrets. Never include them in logs, screenshots, issue reports, or public test fixtures.

## Security design principles

- No password or browser-cookie collection.
- No silent extraction of arbitrary archive paths.
- No automatic network requests in the v0.1 scaffold.
- Use synthetic data in tests and documentation.
