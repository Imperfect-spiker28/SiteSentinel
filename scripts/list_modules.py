from pathlib import Path
for p in sorted(Path('src').rglob('*.py')):
    print(p.as_posix())
