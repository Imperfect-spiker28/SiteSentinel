import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_src_modules_have_docstrings() -> None:
    for py_file in (ROOT / 'src').rglob('*.py'):
        tree = ast.parse(py_file.read_text(encoding='utf-8'))
        assert ast.get_docstring(tree) is not None, f'Missing docstring in {py_file}'
