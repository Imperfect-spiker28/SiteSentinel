from pathlib import Path
for d in ('src', 'tests'):
    for p in (Path('.') / d).rglob('*.py'):
        p.read_text(encoding='utf-8')
