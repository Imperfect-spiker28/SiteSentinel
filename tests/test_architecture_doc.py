from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_architecture_doc_exists() -> None:
    text = (ROOT / 'docs' / 'ARCHITECTURE.md').read_text(encoding='utf-8')
    assert 'Architecture' in text
