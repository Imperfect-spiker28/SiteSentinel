from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_exit_codes_doc_exists() -> None:
    text = (ROOT / 'docs' / 'EXIT_CODES.md').read_text(encoding='utf-8')
    assert '`0`' in text and '`1`' in text
