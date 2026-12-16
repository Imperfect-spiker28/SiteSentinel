from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_no_debugger_statements_in_src() -> None:
    for py in (ROOT / 'src').rglob('*.py'):
        text = py.read_text(encoding='utf-8')
        assert 'breakpoint()' not in text and 'import pdb' not in text
