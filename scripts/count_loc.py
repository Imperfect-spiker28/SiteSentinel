from pathlib import Path
print(sum(len(p.read_text(encoding='utf-8').splitlines()) for p in Path('src').rglob('*.py')))
