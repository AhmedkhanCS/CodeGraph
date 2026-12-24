import argparse
import tempfile
from pathlib import Path

from codegraph.cloner import clone_repo
from codegraph.walker import iter_python_files


def main() -> None:
    parser = argparse.ArgumentParser(prog="codegraph")
    parser.add_argument("url", help="GitHub link of the project to scan")
    args = parser.parse_args()

    folder = Path(tempfile.mkdtemp())
    clone_repo(args.url, folder)
    files = list(iter_python_files(folder))
    print(f"Found {len(files)} Python files")
    for file in files[:10]:
        print(file)


if __name__ == "__main__":
    main()
