import os

def load_file(file_path: str) -> bytes:
    """Load a file as binary."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"{file_path} not found")
    with open(file_path, "rb") as f:
        return f.read()
