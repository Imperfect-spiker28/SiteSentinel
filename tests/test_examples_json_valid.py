import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_example_json_files_valid() -> None:
    for jf in (ROOT / 'examples').rglob('*.json'):
        json.loads(jf.read_text(encoding='utf-8'))
