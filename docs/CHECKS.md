# Checks explained

RepoRadar is an informational helper. Findings are hints for a human maintainer, not proof of a defect.

## Repository essentials

The scanner looks for common project metadata:
- `README.md` (also accepts `README`, `README.rst`, and `README.txt`)
- `LICENSE` (also accepts common license filename variants)
- `.gitignore`
- `pyproject.toml`, `package.json`, or another common project manifest

## Large files

Files larger than the configured threshold are listed. The default threshold is 5 MiB. Large files are not automatically bad; media assets and fixtures may be intentional.

## Duplicate files

Files are grouped by size before SHA-256 hashing to avoid hashing every file unnecessarily. Only byte-identical files are reported. No duplicate is deleted.

## TODO and FIXME markers

RepoRadar searches supported text files for `TODO`, `FIXME`, and `XXX`. It skips binary-looking files and common generated directories. A marker may be intentional documentation, so review the context.

## Exclusions

Default exclusions include common version-control, virtual-environment, dependency, and build folders. Extra exclusions can be supplied with repeated `--exclude` options.
