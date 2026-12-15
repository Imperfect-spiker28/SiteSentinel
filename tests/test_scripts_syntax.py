import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_scripts_parse_cleanly() -> None:
    for py in (ROOT / 'scripts').rglob('*.py'):
        ast.parse(py.read_text(encoding='utf-8'))
