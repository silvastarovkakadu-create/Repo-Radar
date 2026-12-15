from collections import Counter, defaultdict
from pathlib import Path

from reporadar.config import (
    LICENSE_NAMES, MANIFEST_NAMES, README_NAMES, TEXT_EXTENSIONS,
    normalized_excludes,
)
from reporadar.models import Finding, ScanReport
from reporadar.utils import iter_files, sha256_file

def _is_text_candidate(path: Path) -> bool:
    return path.suffix.lower() in TEXT_EXTENSIONS or path.name.lower() in {
        "dockerfile", "makefile", ".gitignore"
    }

def _scan_markers(path: Path, relative: str) -> list[dict[str, str | int]]:
    found = []
    try:
        with path.open("rb") as stream:
            sample = stream.read(8192)
        if b"\0" in sample:
            return found
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return found

    for line_number, line in enumerate(text.splitlines(), 1):
        upper = line.upper()
        for marker in ("TODO", "FIXME", "XXX"):
            position = upper.find(marker)
            if position >= 0:
                found.append({
                    "path": relative,
                    "line": line_number,
                    "marker": marker,
                    "text": line.strip()[:180],
                })
    return found

def scan_repository(
    folder: str | Path,
    large_file_mb: float = 5.0,
    extra_excludes: list[str] | None = None,
) -> ScanReport:
    root = Path(folder).expanduser().resolve()
    if not root.exists():
        raise FileNotFoundError(root)
    if not root.is_dir():
        raise NotADirectoryError(root)
    if large_file_mb < 0:
        raise ValueError("large_file_mb must be zero or greater")

    report = ScanReport(root=str(root))
    files = list(iter_files(root, normalized_excludes(extra_excludes)))
    sizes: dict[int, list[Path]] = defaultdict(list)
    extension_counts: Counter[str] = Counter()
    threshold = int(large_file_mb * 1024 * 1024)

    for path in files:
        try:
            size = path.stat().st_size
        except OSError:
            continue
        relative = path.relative_to(root).as_posix()
        report.files_scanned += 1
        report.total_bytes += size
        extension_counts[path.suffix.lower() or "[no extension]"] += 1
        sizes[size].append(path)

        if size > threshold:
            report.large_files.append({
                "path": relative,
                "bytes": size,
            })
        if _is_text_candidate(path):
            report.markers.extend(_scan_markers(path, relative))

    report.extension_counts = dict(extension_counts)

    # Hash only files sharing a size. No file content is changed.
    digest_groups: dict[str, list[str]] = defaultdict(list)
    for same_size in sizes.values():
        if len(same_size) < 2:
            continue
        for path in same_size:
            try:
                digest_groups[sha256_file(path)].append(
                    path.relative_to(root).as_posix()
                )
            except OSError:
                continue
    report.duplicate_groups = [
        sorted(paths) for paths in digest_groups.values() if len(paths) > 1
    ]

    root_names = {path.name.lower() for path in root.iterdir()}
    if not root_names.intersection(README_NAMES):
        report.findings.append(Finding(
            "WARN", "missing-readme", "No README file found."
        ))
    if not root_names.intersection(LICENSE_NAMES):
        report.findings.append(Finding(
            "WARN", "missing-license", "No common LICENSE file found."
        ))
    if ".gitignore" not in root_names:
        report.findings.append(Finding(
            "INFO", "missing-gitignore", "No .gitignore file found."
        ))
    if not root_names.intersection(MANIFEST_NAMES):
        report.findings.append(Finding(
            "INFO", "missing-manifest", "No common project manifest found."
        ))
    if report.large_files:
        report.findings.append(Finding(
            "WARN", "large-files",
            f"{len(report.large_files)} file(s) exceed the {large_file_mb:g} MB threshold."
        ))
    if report.duplicate_groups:
        report.findings.append(Finding(
            "INFO", "duplicates",
            f"{len(report.duplicate_groups)} group(s) of identical files found."
        ))
    if report.markers:
        report.findings.append(Finding(
            "INFO", "work-markers",
            f"{len(report.markers)} TODO/FIXME/XXX marker(s) found."
        ))

    report.large_files.sort(key=lambda item: (-item["bytes"], item["path"]))
    report.duplicate_groups.sort(key=lambda group: group[0])
    report.markers.sort(key=lambda item: (str(item["path"]), int(item["line"])))
    return report
