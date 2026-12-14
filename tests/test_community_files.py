from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_community_health_files_exist() -> None:
    for rel in ('CONTRIBUTING.md', 'CODE_OF_CONDUCT.md', '.github/CODEOWNERS'):
        assert (ROOT / rel).is_file()
