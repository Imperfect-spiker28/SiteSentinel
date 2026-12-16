from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_monorepo_doc_nonempty() -> None:
    assert (ROOT / 'docs' / 'MONOREPO_USAGE.md').read_text(encoding='utf-8').strip()
