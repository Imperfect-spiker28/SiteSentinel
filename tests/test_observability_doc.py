from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_observability_doc_mentions_json() -> None:
    assert 'JSON' in (ROOT / 'docs' / 'OBSERVABILITY.md').read_text(encoding='utf-8')
