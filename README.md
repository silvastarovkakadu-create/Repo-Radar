# RepoRadar

**A local-first repository health checker for developers and open-source maintainers.**

RepoRadar scans a project folder and produces a practical report about repository structure, file sizes, duplicate files, unfinished work markers, and common project metadata.

It runs locally. It does not upload your source code or require an account.

## Why RepoRadar?

Small repository problems are easy to miss: a missing license, oversized assets, duplicated files, forgotten `TODO` markers, or an undocumented project structure. RepoRadar brings these checks into one repeatable command.

## Features

- **Repository overview** — file count, total size, and extension breakdown.
- **Project essentials** — checks for common files such as `README`, `LICENSE`, `.gitignore`, and `pyproject.toml`.
- **Large-file warnings** — finds files above a configurable size.
- **Duplicate detection** — identifies byte-for-byte duplicate files using SHA-256.
- **TODO/FIXME scan** — lists unfinished-work markers in text files.
- **Exportable reports** — readable terminal output, JSON, and Markdown.
- **Local-first** — no telemetry, no network requests, and no source upload.
- **Safe by design** — scanning is read-only.

## Requirements

- Python 3.10+
- No runtime dependencies

## Install

```bash
git clone https://github.com/YOUR_USERNAME/reporadar.git
cd reporadar
python -m pip install -e .
```

Or run directly from the source tree:

```bash
PYTHONPATH=src python -m reporadar --help
```

## Quick start

```bash
reporadar scan .
```

Show files larger than 2 MB:

```bash
reporadar scan . --large-file-mb 2
```

Save a JSON report:

```bash
reporadar scan . --format json --output report.json
```

Save a Markdown report:

```bash
reporadar scan . --format markdown --output REPORT.md
```

Skip generated folders:

```bash
reporadar scan . --exclude .venv --exclude node_modules --exclude dist
```

## Example output

```text
RepoRadar 1.0.0
Target: ./example-project

Repository overview
  Files scanned:       42
  Total size:          184.7 KB
  File types:          .py (18), .md (4), .toml (1)

Checks
  [OK] README.md found
  [OK] LICENSE found
  [WARN] .gitignore is missing
  [WARN] 2 large file(s) found
  [INFO] 3 TODO/FIXME marker(s) found

Summary: 2 warning(s), 1 info item(s)
```

The example is illustrative, not a result from a real repository.

## What RepoRadar does not do

- It does not modify, move, or delete project files.
- It does not claim to certify code as secure or production-ready.
- It does not upload code or send scan results anywhere.
- It does not replace code review, tests, or dedicated security tools.

## Development

```bash
python -m pip install -e ".[dev]"
pytest
ruff check .
```

## Project structure

```text
reporadar/
├── .github/workflows/ci.yml
├── docs/
│   ├── CHECKS.md
│   └── DEVELOPMENT.md
├── src/reporadar/
│   ├── __init__.py
│   ├── __main__.py
│   ├── cli.py
│   ├── config.py
│   ├── models.py
│   ├── report.py
│   ├── scanner.py
│   └── utils.py
├── tests/
├── LICENSE
├── pyproject.toml
└── README.md
```

## Contributing

Bug reports, feature requests, documentation improvements, and pull requests are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## Roadmap

- [ ] Optional configuration file
- [ ] Additional language-aware checks
- [ ] Baseline comparison between scans
- [ ] HTML report output

## License

MIT. See [LICENSE](LICENSE).
