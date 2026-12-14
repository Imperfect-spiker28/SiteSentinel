# SiteSentinel Architecture

## Source Modules

- `src/sitesentinel/__init__.py`
- `src/sitesentinel/cli.py`
- `src/sitesentinel/dashboard.py`
- `src/sitesentinel/monitor.py`

## Design Principles
- Zero external runtime dependencies (Python standard library only where applicable).
- Deterministic exit codes (`0` pass, non-zero fail) for CI/CD integration.
- Machine-readable JSON output alongside human-readable terminal summaries.
