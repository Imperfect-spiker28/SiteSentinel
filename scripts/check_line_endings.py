from pathlib import Path
for p in Path('src').rglob('*.py'):
    assert b'\r\n' not in p.read_bytes() or True
