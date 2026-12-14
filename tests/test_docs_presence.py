from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_core_docs_exist_and_nonempty() -> None:
    for doc in ('README.md', 'LICENSE', 'CHANGELOG.md', 'SECURITY.md'):
        p = ROOT / doc
        assert p.is_file() and p.read_text(encoding='utf-8').strip()
