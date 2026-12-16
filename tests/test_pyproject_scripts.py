from pathlib import Path
import tomllib

ROOT = Path(__file__).resolve().parents[1]


def test_pyproject_defines_cli_script() -> None:
    data = tomllib.loads((ROOT / 'pyproject.toml').read_text(encoding='utf-8'))
    assert 'scripts' in data.get('project', {})
