import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_no_wildcard_imports_in_src() -> None:
    for py in (ROOT / 'src').rglob('*.py'):
        tree = ast.parse(py.read_text(encoding='utf-8'))
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom):
                assert all(alias.name != '*' for alias in node.names)
