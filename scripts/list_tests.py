from pathlib import Path
for p in sorted(Path('tests').rglob('test_*.py')):
    print(p.as_posix())
