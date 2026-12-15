import argparse
import sys
from pathlib import Path

from reporadar import __version__
from reporadar.report import render_json, render_markdown, render_terminal
from reporadar.scanner import scan_repository

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="reporadar",
        description="Inspect a project folder and create a read-only health report.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)
    scan = sub.add_parser("scan", help="Scan a repository folder.")
    scan.add_argument("folder", nargs="?", default=".", type=Path)
    scan.add_argument(
        "--large-file-mb", type=float, default=5.0,
        help="Warn about files larger than this size in MB (default: 5).",
    )
    scan.add_argument(
        "--exclude", action="append", default=[],
        help="Directory name to skip. Can be repeated.",
    )
    scan.add_argument(
        "--format", choices=("terminal", "json", "markdown"), default="terminal",
        help="Report format.",
    )
    scan.add_argument("--output", type=Path, help="Write report to this path instead of stdout.")
    return parser

def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        report = scan_repository(
            args.folder,
            large_file_mb=args.large_file_mb,
            extra_excludes=args.exclude,
        )
        renderers = {
            "terminal": render_terminal,
            "json": render_json,
            "markdown": render_markdown,
        }
        output = renderers[args.format](report)
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(output + "\n", encoding="utf-8")
            print(f"Report saved to {args.output}")
        else:
            print(output)
        return 0
    except (OSError, ValueError) as error:
        print(f"reporadar: error: {error}", file=sys.stderr)
        return 2
