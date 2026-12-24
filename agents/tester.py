
import subprocess
import sys
from pathlib import Path

# Project workspace directory
WORKSPACE = Path(__file__).resolve().parent.parent / "workspace"


def test_code(filename):
    """
    Executes a Python file and captures its output.
    """

    # Prevent access to files outside workspace
    if Path(filename).name != filename:
        return "Error: Only filenames are allowed."

    # Allow only Python files
    if Path(filename).suffix != ".py":
        return "Error: Only Python files can be tested."

    file_path = WORKSPACE / filename

    if not file_path.is_file():
        return f"Error: {filename} does not exist."

    try:
        result = subprocess.run(
            [sys.executable, str(file_path)],
            capture_output=True,
            text=True,
            timeout=10,
            cwd=WORKSPACE
        )

        return {
            "status": "PASSED" if result.returncode == 0 else "FAILED",
            "output": result.stdout,
            "error": result.stderr
        }

    except subprocess.TimeoutExpired:
        return {
            "status": "FAILED",
            "output": "",
            "error": "Execution timed out after 10 seconds."
        }
