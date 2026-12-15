import json
from reporadar.models import ScanReport, Finding
from reporadar.report import render_json, render_markdown, render_terminal

def sample_report():
    report = ScanReport(root="/tmp/demo", files_scanned=2, total_bytes=10)
    report.extension_counts = {".py": 2}
    report.findings.append(Finding("WARN", "missing-license", "No license found."))
    return report

def test_json_report_is_valid():
    data = json.loads(render_json(sample_report()))
    assert data["files_scanned"] == 2
    assert data["summary"]["warnings"] == 1

def test_markdown_report_contains_findings():
    output = render_markdown(sample_report())
    assert "# RepoRadar report" in output
    assert "missing-license" in output

def test_terminal_report_contains_summary():
    output = render_terminal(sample_report())
    assert "Repository overview" in output
    assert "1 warning(s)" in output
