import subprocess

import pytest

from codegraph.cloner import clone_repo


def make_local_repo(path):
    path.mkdir()
    (path / "app.py").write_text("print('hi')")
    git = ["git", "-c", "user.name=test", "-c", "user.email=test@example.com"]
    subprocess.run(git + ["init"], cwd=path, check=True)
    subprocess.run(git + ["add", "."], cwd=path, check=True)
    subprocess.run(git + ["commit", "-m", "first"], cwd=path, check=True)


def test_clone_copies_files(tmp_path):
    source = tmp_path / "source"
    make_local_repo(source)
    dest = tmp_path / "copy"
    clone_repo(str(source), dest)
    assert (dest / "app.py").exists()


def test_clone_bad_link_raises(tmp_path):
    with pytest.raises(subprocess.CalledProcessError):
        clone_repo(str(tmp_path / "does-not-exist"), tmp_path / "copy")
