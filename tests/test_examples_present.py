from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_examples_directory_populated() -> None:
    ex = ROOT / 'examples'
    assert ex.is_dir()
    assert (ex / 'README.md').is_file()
