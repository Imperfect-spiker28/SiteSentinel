from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_all_test_files_contain_tests() -> None:
    for tf in (ROOT / 'tests').glob('test_*.py'):
        assert 'def test_' in tf.read_text(encoding='utf-8')
