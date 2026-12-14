from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_license_identifies_mit_and_author() -> None:
    text = (ROOT / 'LICENSE').read_text(encoding='utf-8')
    assert 'MIT License' in text
    assert 'Anwin C M' in text
