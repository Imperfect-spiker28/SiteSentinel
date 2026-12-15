from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_sarif_spec_doc_present() -> None:
    assert 'SARIF' in (ROOT / 'docs' / 'SARIF_SCHEMA.md').read_text(encoding='utf-8')
