# Contributing to SiteSentinel

## Local Setup

```bash
git clone https://github.com/Imperfect-spiker28/SiteSentinel.git
cd SiteSentinel
pip install -e .
pip install pytest
pytest -v
```

## Pull Request Guidelines
1. Keep changes focused and add unit tests for new behavior.
2. Ensure `pytest -v` passes across all existing and new tests.
3. Update `README.md` or `CHANGELOG.md` when adding CLI flags or rules.
