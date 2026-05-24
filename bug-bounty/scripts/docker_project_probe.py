#!/usr/bin/env python3
"""Inspect a repository for likely local Docker run paths."""

from __future__ import annotations

import argparse
import json
import shlex
from pathlib import Path


COMPOSE_FILES = [
    "compose.yaml",
    "compose.yml",
    "docker-compose.yaml",
    "docker-compose.yml",
]
IGNORED_DIRS = {
    ".git",
    ".hg",
    ".svn",
    ".tox",
    ".venv",
    "__pycache__",
    "build",
    "dist",
    "node_modules",
    "target",
    "vendor",
}
MAX_COMPOSE_DEPTH = 4

SERVICE_HINTS = {
    "package.json": "Node/JavaScript project; inspect scripts for dev/start commands.",
    "pyproject.toml": "Python project; inspect dependencies and app entry points.",
    "requirements.txt": "Python project; create an isolated environment if Docker is absent.",
    "Gemfile": "Ruby project; inspect Rails/Rack commands and database requirements.",
    "go.mod": "Go project; inspect main packages and service ports.",
    "pom.xml": "Java/Maven project; inspect Spring or servlet configuration.",
    "build.gradle": "Java/Gradle project; inspect application plugin and bootRun tasks.",
    ".env.example": "Environment template exists; copy to .env only after reviewing values.",
}


def rel(path: Path, root: Path) -> str:
    return str(path.relative_to(root))


def is_ignored(path: Path, root: Path) -> bool:
    return any(part in IGNORED_DIRS for part in path.relative_to(root).parts)


def is_within_depth(path: Path, root: Path, max_depth: int) -> bool:
    return len(path.relative_to(root).parts) <= max_depth


def find_named_files(root: Path, names: list[str], max_depth: int) -> list[Path]:
    matches: list[Path] = []
    for name in names:
        for path in root.rglob(name):
            if not path.is_file():
                continue
            if is_ignored(path, root) or not is_within_depth(path, root, max_depth):
                continue
            matches.append(path)
    return sorted(matches, key=lambda path: (len(path.relative_to(root).parts), rel(path, root)))


def compose_commands(compose_file: str) -> list[str]:
    path = Path(compose_file)
    if path.parent == Path("."):
        compose_arg = shlex.quote(compose_file)
        return [
            f"docker compose -f {compose_arg} config",
            f"docker compose -f {compose_arg} up --build",
        ]

    workdir = shlex.quote(str(path.parent))
    compose_arg = shlex.quote(path.name)
    return [
        f"cd {workdir} && docker compose -f {compose_arg} config",
        f"cd {workdir} && docker compose -f {compose_arg} up --build",
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description="Probe a project for Docker/local run hints.")
    parser.add_argument("root", nargs="?", default=".", help="Project root to inspect")
    args = parser.parse_args()

    root = Path(args.root).expanduser().resolve()
    compose = [rel(path, root) for path in find_named_files(root, COMPOSE_FILES, MAX_COMPOSE_DEPTH)]
    dockerfiles = [
        rel(path, root)
        for path in sorted(root.rglob("Dockerfile*"))
        if path.is_file() and not is_ignored(path, root)
    ]
    hints = [
        {"file": name, "hint": hint}
        for name, hint in SERVICE_HINTS.items()
        if (root / name).exists()
    ]

    commands: list[str] = []
    if compose:
        commands.extend(compose_commands(compose[0]))
    elif "Dockerfile" in dockerfiles:
        commands.extend([
            "docker build -t local-target .",
            "docker run --rm -p 127.0.0.1:8080:8080 local-target",
        ])

    data = {
        "root": str(root),
        "compose_files": compose,
        "dockerfiles": dockerfiles,
        "project_hints": hints,
        "suggested_commands": commands,
        "safety_notes": [
            "Bind services to 127.0.0.1 unless external exposure is required.",
            "Review .env values before starting dependencies.",
            "Do not connect local validation to production services unless the program explicitly permits it.",
        ],
    }
    print(json.dumps(data, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
