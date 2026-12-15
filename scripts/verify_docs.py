from pathlib import Path
for f in ('README.md', 'LICENSE', 'CHANGELOG.md'):
    assert (Path('.') / f).is_file()
