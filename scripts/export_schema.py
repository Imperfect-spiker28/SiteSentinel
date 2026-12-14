import json
from pathlib import Path

if __name__ == '__main__':
    print(json.dumps({'repo': 'SiteSentinel', 'files': len(list(Path('.').rglob('*.py')))}, indent=2))
