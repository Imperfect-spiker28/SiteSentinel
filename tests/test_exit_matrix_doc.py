from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_exit_matrix_doc_present() -> None:
    assert '--strict' in (ROOT / 'docs' / 'EXIT_CODE_MATRIX.md').read_text(encoding='utf-8')
