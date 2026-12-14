from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_source_and_docs_are_valid_utf8() -> None:
    for folder in ('src', 'docs', 'tests'):
        p = ROOT / folder
        if p.is_dir():
            for f in p.rglob('*'):
                if f.is_file() and f.suffix in {'.py', '.md', '.yml', '.yaml'}:
                    f.read_text(encoding='utf-8')
