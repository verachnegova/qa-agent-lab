from pathlib import Path


def read_requirement(path: str) -> str:
    """Read a text file and return its whole content as one string."""
    file_path = Path(path)

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    text = file_path.read_text(encoding="utf-8-sig")

    if not text.strip():
        raise ValueError(f"File is empty: {path}")

    return text