from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_readme_has_substantial_content() -> None:
    lines = [l for l in (ROOT / 'README.md').read_text(encoding='utf-8').splitlines() if l.strip()]
    assert len(lines) >= 5
