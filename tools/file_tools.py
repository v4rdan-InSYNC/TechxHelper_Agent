
from pathlib import Path
WORKSPACE = Path(__file__).resolve().parent.parent / "workspace"


def create_file(filename, content):
    """
    Creates a new file inside the workspace.
    """
    if Path(filename).name != filename:
        return "Error: Only filenames are allowed."
    allowed_extensions = {".py", ".html", ".css", ".js", ".md", ".txt"}

    if Path(filename).suffix not in allowed_extensions:
        return "Error: File type not allowed."

    WORKSPACE.mkdir(exist_ok=True)

    file_path = WORKSPACE / filename

    if file_path.exists():
        return f"Error: {filename} already exists."
    file_path.write_text(content, encoding="utf-8")

    return f"Successfully created {filename}!"

def read_file(filename):
    """
    Reads an existing file from the workspace.
    """

    if Path(filename).name != filename:
        return "Error: Only filenames are allowed."

    file_path = WORKSPACE / filename

    if not file_path.exists():
        return f"Error: {filename} does not exist."

    return file_path.read_text(encoding="utf-8")

def read_file(filename):
    """Reads a file from the workspace."""

    if Path(filename).name != filename:
        return "Error: Only filenames are allowed."

    file_path = WORKSPACE / filename

    if not file_path.exists():
        return f"Error: {filename} does not exist."

    return file_path.read_text(encoding="utf-8")


def list_files():
    """Lists all files in the workspace."""

    WORKSPACE.mkdir(exist_ok=True)

    files = [file.name for file in WORKSPACE.iterdir() if file.is_file()]

    if not files:
        return "Workspace is empty."

    return files