from reporadar.cli import main

def test_cli_writes_json_report(tmp_path):
    output = tmp_path / "report.json"
    result = main(["scan", str(tmp_path), "--format", "json", "--output", str(output)])
    assert result == 0
    assert output.exists()
    assert '"files_scanned"' in output.read_text(encoding="utf-8")

def test_cli_invalid_folder_returns_error(tmp_path):
    result = main(["scan", str(tmp_path / "missing")])
    assert result == 2
