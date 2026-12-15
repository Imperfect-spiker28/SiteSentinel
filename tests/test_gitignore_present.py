from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_gitignore_excludes_pycache() -> None:
    assert '__pycache__' in (ROOT / '.gitignore').read_text(encoding='utf-8')
