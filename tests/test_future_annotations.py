from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_core_modules_parse_cleanly() -> None:
    import ast
    for py in (ROOT / 'src').rglob('*.py'):
        ast.parse(py.read_text(encoding='utf-8'))
