from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_env_vars_doc_exists() -> None:
    assert 'PYTHONPATH' in (ROOT / 'docs' / 'ENVIRONMENT_VARS.md').read_text(encoding='utf-8')
