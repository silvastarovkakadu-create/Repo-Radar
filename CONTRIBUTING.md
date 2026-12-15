# Contributing to RepoRadar

Thanks for considering a contribution.

## Before you start

1. Check existing issues and pull requests.
2. For larger changes, open an issue to discuss the approach.
3. Keep the tool local-first and read-only.

## Development setup

```bash
git clone https://github.com/YOUR_USERNAME/reporadar.git
cd reporadar
python -m venv .venv
. .venv/bin/activate
python -m pip install -e ".[dev]"
```

## Quality checks

```bash
pytest
ruff check .
```

## Pull requests

- Explain the problem and the proposed change.
- Add or update tests.
- Update documentation when behavior changes.
- Avoid adding runtime dependencies unless there is a strong reason.
- Never include real credentials, tokens, or private project data in tests.

## Code style

Use clear names, type hints for public functions, and small focused modules. Keep compatibility with Python 3.10+.
