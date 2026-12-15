# Development notes

## Architecture

- `models.py` defines the report data structures.
- `config.py` contains scan defaults and supported text extensions.
- `utils.py` provides filesystem and formatting helpers.
- `scanner.py` performs read-only discovery and checks.
- `report.py` renders terminal, JSON, and Markdown output.
- `cli.py` parses arguments and coordinates the scan.

## Design principles

1. Read-only scanning.
2. No network access or telemetry.
3. No mandatory third-party runtime dependencies.
4. Clear findings with file paths and actionable context.
5. Tests use temporary directories and never inspect the developer's real files.

## Adding a check

Implement the check in a focused helper, add its result to the report model, cover normal and edge cases with tests, and document the behavior in `CHECKS.md`.
