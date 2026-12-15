from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_readme_starts_with_heading() -> None:
    text = (ROOT / 'README.md').read_text(encoding='utf-8').lstrip()
    assert text.startswith('#')
