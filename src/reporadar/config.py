from pathlib import Path

DEFAULT_EXCLUDES = {
    ".git", ".hg", ".svn", ".venv", "venv", "__pycache__",
    "node_modules", "dist", "build", ".mypy_cache", ".pytest_cache",
    ".ruff_cache", ".tox", ".next", ".idea", ".vscode",
}

TEXT_EXTENSIONS = {
    ".py", ".pyi", ".js", ".jsx", ".ts", ".tsx", ".java", ".kt",
    ".go", ".rs", ".c", ".h", ".cpp", ".hpp", ".cs", ".php",
    ".rb", ".swift", ".html", ".css", ".scss", ".json", ".toml",
    ".yaml", ".yml", ".xml", ".md", ".rst", ".txt", ".sh",
    ".bat", ".ps1", ".sql", ".ini", ".cfg", ".env.example",
}

README_NAMES = {"readme", "readme.md", "readme.rst", "readme.txt"}
LICENSE_NAMES = {"license", "license.md", "license.txt", "licence", "copying"}
MANIFEST_NAMES = {
    "pyproject.toml", "setup.py", "setup.cfg", "package.json",
    "cargo.toml", "go.mod", "pom.xml", "build.gradle", "composer.json",
}

def normalized_excludes(extra: list[str] | None = None) -> set[str]:
    return DEFAULT_EXCLUDES | {item for item in (extra or []) if item}
