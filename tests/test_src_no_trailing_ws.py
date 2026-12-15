from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_src_has_minimal_whitespace_hygiene() -> None:
    for py in (ROOT / 'src').rglob('*.py'):
        assert py.read_text(encoding='utf-8').endswith('\n')
