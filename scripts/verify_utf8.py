from pathlib import Path
for p in Path('.').rglob('*.py'):
    p.read_text(encoding='utf-8')
