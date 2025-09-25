import pytest
from file_processor import FileProcessor


def test_file_write_read(tmpdir):
    file = tmpdir.join("testfile.txt")
    FileProcessor.write_to_file(str(file), "Hello, World!")
    content = FileProcessor.read_from_file(str(file))
    assert content == "Hello, World!"


def test_file_write_read_empty(tmpdir):
    file = tmpdir.join("empty.txt")
    FileProcessor.write_to_file(str(file), "")
    content = FileProcessor.read_from_file(str(file))
    assert content == ""


def test_file_write_read_large(tmpdir):
    file = tmpdir.join("large.txt")
    data = "A" * 10**6
    FileProcessor.write_to_file(str(file), data)
    content = FileProcessor.read_from_file(str(file))
    assert content == data


def test_file_not_found():
    with pytest.raises(FileNotFoundError):
        FileProcessor.read_from_file("nonexistent.txt")
