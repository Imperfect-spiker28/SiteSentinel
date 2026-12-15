from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_no_subprocess_shell_true_in_src() -> None:
    for py in (ROOT / 'src').rglob('*.py'):
        assert 'shell=True' not in py.read_text(encoding='utf-8')
