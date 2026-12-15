from reporadar.scanner import scan_repository

def make_project(path):
    (path / "README.md").write_text("# Demo", encoding="utf-8")
    (path / "LICENSE").write_text("MIT", encoding="utf-8")
    (path / ".gitignore").write_text("__pycache__/", encoding="utf-8")
    (path / "pyproject.toml").write_text("[project]", encoding="utf-8")

def test_scan_counts_files_and_extensions(tmp_path):
    make_project(tmp_path)
    (tmp_path / "main.py").write_text("print('hi')", encoding="utf-8")
    report = scan_repository(tmp_path)
    assert report.files_scanned == 5
    assert report.extension_counts[".py"] == 1
    assert report.warning_count == 0

def test_missing_essentials_are_reported(tmp_path):
    (tmp_path / "app.py").write_text("pass", encoding="utf-8")
    report = scan_repository(tmp_path)
    codes = {finding.code for finding in report.findings}
    assert "missing-readme" in codes
    assert "missing-license" in codes
    assert "missing-gitignore" in codes

def test_excluded_directory_is_skipped(tmp_path):
    (tmp_path / "app.py").write_text("pass", encoding="utf-8")
    hidden = tmp_path / "node_modules"
    hidden.mkdir()
    (hidden / "package.js").write_text("large", encoding="utf-8")
    report = scan_repository(tmp_path)
    assert report.files_scanned == 1

def test_large_file_detection(tmp_path):
    (tmp_path / "large.bin").write_bytes(b"x" * 20)
    report = scan_repository(tmp_path, large_file_mb=0)
    assert len(report.large_files) == 1

def test_duplicate_detection(tmp_path):
    (tmp_path / "a.txt").write_text("same", encoding="utf-8")
    (tmp_path / "b.txt").write_text("same", encoding="utf-8")
    report = scan_repository(tmp_path)
    assert report.duplicate_groups == [["a.txt", "b.txt"]]

def test_todo_marker_detection(tmp_path):
    (tmp_path / "main.py").write_text("# TODO: finish this\n# FIXME later\n", encoding="utf-8")
    report = scan_repository(tmp_path)
    assert [item["marker"] for item in report.markers] == ["TODO", "FIXME"]

def test_scan_rejects_file_path(tmp_path):
    file = tmp_path / "file.txt"
    file.write_text("x", encoding="utf-8")
    try:
        scan_repository(file)
    except NotADirectoryError:
        pass
    else:
        raise AssertionError("Expected NotADirectoryError")

def test_negative_threshold_rejected(tmp_path):
    try:
        scan_repository(tmp_path, large_file_mb=-1)
    except ValueError:
        pass
    else:
        raise AssertionError("Expected ValueError")
