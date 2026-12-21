from collections.abc import Iterator
from pathlib import Path

IGNORE = {".git", ".venv", "venv", "__pycache__", "node_modules"}


def iter_python_files(root: Path) -> Iterator[Path]:
    for item in sorted(root.iterdir()):
        if item.is_dir():
            if item.name not in IGNORE and not item.is_symlink():
                for found in iter_python_files(item):
                    yield Path(item.name) / found
        elif item.suffix == ".py":
            yield Path(item.name)


if __name__ == "__main__":
    for file in iter_python_files(Path(".")):
        print(file)