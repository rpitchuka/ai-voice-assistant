import subprocess
import sys
import os

def test_health_runs():

    # to ensure script runs and prints 'pipeline ready'
    env = os.environ.copy()
    env["RUN_MODE"] = "test"
    
    # Use sys.executable to ensure the current venv's Python
    result = subprocess.run(
        [sys.executable, "app.py", "--debug"],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        env=env,
        text=True
    )
    assert result.returncode == 0, f"app.py failed:\n{result.stdout}"
    assert "pipeline ready" in result.stdout.lower()
