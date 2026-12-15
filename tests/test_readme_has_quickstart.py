from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_readme_has_code_block() -> None:
    assert '```' in (ROOT / 'README.md').read_text(encoding='utf-8')
