# Security Policy

## Reporting a vulnerability

Please report security issues privately through this repository's
**Security → Report a vulnerability** page (GitHub private vulnerability
reporting). Do not open a public issue for a suspected vulnerability.

We aim to acknowledge reports within 3 business days. We follow coordinated
disclosure: we will confirm the issue, work on a fix with you, and credit you
in the release notes unless you prefer otherwise.

## Supported versions

The latest released version of machineuse receives security fixes.

## Scope

Reports are in scope when they affect:

- Container isolation and escape from a browser container
- Instance keys, access sessions and authentication (`machineuse/core/auth.py`)
- Container runtime and lifecycle management (`machineuse/core/containers`,
  `machineuse/core/lifecycle.py`)
- The control-plane API and per-instance routing
- Snapshot storage and access
