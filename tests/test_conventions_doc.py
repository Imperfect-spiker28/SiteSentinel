from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_conventions_doc_nonempty() -> None:
    assert (ROOT / 'docs' / 'CONVENTIONS.md').read_text(encoding='utf-8').strip()
