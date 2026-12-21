import pytest

from codegraph.walker import iter_python_files


def make(root, name):
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("")


def found(root):
    return [p.as_posix() for p in iter_python_files(root)]


def test_finds_nested_files(tmp_path):
    make(tmp_path, "app.py")
    make(tmp_path, "pkg/utils.py")
    assert found(tmp_path) == ["app.py", "pkg/utils.py"]


def test_skips_other_files(tmp_path):
    make(tmp_path, "README.md")
    assert found(tmp_path) == []


def test_skips_ignored_folders(tmp_path):
    make(tmp_path, ".venv/lib/junk.py")
    assert found(tmp_path) == []


def test_rejects_a_file(tmp_path):
    make(tmp_path, "app.py")
    with pytest.raises(NotADirectoryError):
        found(tmp_path / "app.py")