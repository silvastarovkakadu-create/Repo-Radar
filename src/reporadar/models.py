from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

@dataclass
class Finding:
    level: str
    code: str
    message: str
    path: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

@dataclass
class ScanReport:
    root: str
    files_scanned: int = 0
    total_bytes: int = 0
    extension_counts: dict[str, int] = field(default_factory=dict)
    large_files: list[dict[str, Any]] = field(default_factory=list)
    duplicate_groups: list[list[str]] = field(default_factory=list)
    markers: list[dict[str, str | int]] = field(default_factory=list)
    findings: list[Finding] = field(default_factory=list)

    @property
    def warning_count(self) -> int:
        return sum(item.level == "WARN" for item in self.findings)

    @property
    def info_count(self) -> int:
        return sum(item.level == "INFO" for item in self.findings)

    def to_dict(self) -> dict[str, Any]:
        return {
            "root": self.root,
            "files_scanned": self.files_scanned,
            "total_bytes": self.total_bytes,
            "extension_counts": dict(sorted(self.extension_counts.items())),
            "large_files": self.large_files,
            "duplicate_groups": self.duplicate_groups,
            "markers": self.markers,
            "findings": [item.to_dict() for item in self.findings],
            "summary": {
                "warnings": self.warning_count,
                "info": self.info_count,
            },
        }
