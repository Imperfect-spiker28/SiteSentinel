# SiteSentinel

Zero-dependency multi-endpoint uptime, latency, TLS certificate expiry monitor, and static status dashboard generator.

## Features

- **Concurrent endpoint probing** — Checks HTTP/HTTPS targets in parallel with configurable timeouts, expected status codes, and body substring assertions.
- **TLS certificate expiry tracking** — Inspects X.509 certificate `notAfter` timestamps on HTTPS targets and warns when expiry is approaching.
- **SQLite check history** — Stores probe results locally to compute rolling uptime percentages and latency metrics without external databases.
- **Static HTML status dashboard** — Exports a self-contained status page (`status.html`) suitable for GitHub Pages, S3, or Nginx.
- **CI-ready gates** — Supports `--json` output and `--fail-on-down` exit codes for scheduled GitHub Actions monitoring.

## Installation

```bash
pip install -e .
```

## Usage

```bash
# Probe targets defined in JSON and record history in SQLite
sitesentinel check examples/targets.json --db sitesentinel.db --fail-on-down

# Generate a standalone HTML status page from recorded history
sitesentinel dashboard --db sitesentinel.db --output status.html
```

## CI Integration

A ready-to-use GitHub Actions workflow is included in [`docs/ci.yml`](docs/ci.yml).
