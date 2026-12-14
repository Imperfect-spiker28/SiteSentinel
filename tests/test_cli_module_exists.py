from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_cli_entrypoint_defines_main() -> None:
    cli_files = list((ROOT / 'src').rglob('cli.py'))
    assert cli_files, 'Expected at least one cli.py'
    for cli in cli_files:
        assert 'def main' in cli.read_text(encoding='utf-8')
