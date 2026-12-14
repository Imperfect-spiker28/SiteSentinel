import os
import subprocess
import sys


def test_cli_help_exits_zero() -> None:
    env = dict(os.environ)
    env['PYTHONPATH'] = 'src'
    res = subprocess.run([sys.executable, '-m', 'sitesentinel.cli', '--help'], capture_output=True, text=True, env=env)
    assert res.returncode == 0
    assert 'usage:' in res.stdout.lower()
