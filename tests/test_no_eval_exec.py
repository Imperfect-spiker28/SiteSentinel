import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_no_eval_or_exec_in_src() -> None:
    for py in (ROOT / 'src').rglob('*.py'):
        tree = ast.parse(py.read_text(encoding='utf-8'))
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                assert node.func.id not in {'eval', 'exec'}
