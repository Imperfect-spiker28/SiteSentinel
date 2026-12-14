from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_pyproject_contains_required_fields() -> None:
    text = (ROOT / 'pyproject.toml').read_text(encoding='utf-8')
    assert '[project]' in text
    assert 'requires-python' in text
