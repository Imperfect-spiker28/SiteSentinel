from pathlib import Path
import py_compile

ROOT = Path(__file__).resolve().parents[1]


def test_all_python_sources_compile() -> None:
    for py_file in (ROOT / 'src').rglob('*.py'):
        py_compile.compile(str(py_file), doraise=True)
