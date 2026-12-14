from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_git_hygiene_files_present() -> None:
    for name in ('.gitignore', '.editorconfig', '.gitattributes'):
        assert (ROOT / name).is_file()
