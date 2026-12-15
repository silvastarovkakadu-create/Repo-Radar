import hashlib
from pathlib import Path
from typing import Iterator

def iter_files(root: Path, excluded_names: set[str]) -> Iterator[Path]:
    """Yield files recursively while pruning excluded directory names."""
    for current, dirs, names in __import__("os").walk(root):
        dirs[:] = sorted(name for name in dirs if name not in excluded_names)
        for name in sorted(names):
            path = Path(current) / name
            if path.is_file():
                yield path

def sha256_file(path: Path, chunk_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(chunk_size), b""):
            digest.update(chunk)
    return digest.hexdigest()

def human_size(size: int) -> str:
    value = float(size)
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if value < 1024 or unit == "TB":
            return f"{value:.1f} {unit}" if unit != "B" else f"{int(value)} B"
        value /= 1024
    return f"{value:.1f} TB"
