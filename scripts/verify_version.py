from pathlib import Path
import tomllib
print(tomllib.loads(Path('pyproject.toml').read_text(encoding='utf-8'))['project']['version'])
