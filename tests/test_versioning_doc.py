from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_versioning_doc_mentions_semver() -> None:
    assert 'SemVer' in (ROOT / 'docs' / 'VERSIONING.md').read_text(encoding='utf-8')
