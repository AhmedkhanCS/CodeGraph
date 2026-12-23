import subprocess
import tempfile
from pathlib import Path


def clone_repo(url: str, dest: Path) -> Path:
    subprocess.run(
        ["git", "clone", "--depth", "1", "--", url, str(dest)],
        check=True,
        timeout=120,
    )
    return dest


if __name__ == "__main__":
    folder = Path(tempfile.mkdtemp())
    clone_repo("https://github.com/pallets/click", folder)
    print("Downloaded to", folder)
