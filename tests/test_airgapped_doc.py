from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_airgapped_doc_mentions_offline() -> None:
    assert 'offline' in (ROOT / 'docs' / 'AIRGAPPED_USAGE.md').read_text(encoding='utf-8').lower()
