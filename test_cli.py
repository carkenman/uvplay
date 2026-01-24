import subprocess
import sys

def test_cli_prints_name():
    out = subprocess.check_output([sys.executable, "cli.py", "Carl"], text=True)
    assert "Hello Carl" in out
