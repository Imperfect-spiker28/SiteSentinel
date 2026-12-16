from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_container_doc_mentions_python() -> None:
    assert 'python:' in (ROOT / 'docs' / 'CONTAINER_USAGE.md').read_text(encoding='utf-8')
