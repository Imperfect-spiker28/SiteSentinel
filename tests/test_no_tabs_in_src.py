from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_no_tab_indentation_in_src() -> None:
    for py_file in (ROOT / 'src').rglob('*.py'):
        assert '\t' not in py_file.read_text(encoding='utf-8')
