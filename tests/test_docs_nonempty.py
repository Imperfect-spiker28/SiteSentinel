from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_all_docs_markdown_nonempty() -> None:
    for md in (ROOT / 'docs').rglob('*.md'):
        assert md.read_text(encoding='utf-8').strip()
