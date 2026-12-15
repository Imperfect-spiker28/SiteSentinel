# SiteSentinel Threat Model

- Treats all scanned repository files and inputs as untrusted.
- Avoids `eval`, `exec`, and `shell=True`.
