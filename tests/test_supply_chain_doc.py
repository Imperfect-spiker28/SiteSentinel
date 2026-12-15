from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_supply_chain_doc_present() -> None:
    assert 'standard library' in (ROOT / 'docs' / 'SUPPLY_CHAIN.md').read_text(encoding='utf-8').lower()
