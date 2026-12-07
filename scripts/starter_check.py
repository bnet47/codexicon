#!/usr/bin/env python3
"""Pre-initialization checks for a generated Codexicon starter."""

from __future__ import annotations

import argparse
import re
from pathlib import Path
from tempfile import TemporaryDirectory

import codexicon


ROOT = Path(__file__).resolve().parents[1]
CONTRACT = """# Specification: Disposable starter smoke check

**Status:** ACTIVE

## Outcome

Detect a queued starter smoke task.

## Requirements

- **R-001:** Select a runnable task.

## Interfaces

- **I-001:** The local task selector reports a task ID.

## Acceptance

- **A-001:** Selection is READY for T-001.

## Anti-goals

- **AG-001:** The check does not change the project contract.

## Assumptions

- The check uses a disposable directory.

## Amendments

- **2026-12-07:** Created the starter smoke case.
"""
REGISTER = """# Task Register

| id | state | requirement | interface | scope | verification |
| --- | --- | --- | --- | --- | --- |
| T-001 | TODO | R-001 | I-001 | `README.md` | `python scripts/starter_check.py test` |
"""


def lint(root: Path) -> None:
    if codexicon.doctor(root):
        raise ValueError("harness diagnostics reported an error")
    for relative in ("README.md", "AGENTS.md", "START_HERE.md"):
        document = codexicon.checked_path(root, relative)
        for link in re.findall(r"\]\(([^\s)]+)\)", document.read_text(encoding="utf-8")):
            destination = link.split("#", 1)[0]
            if not destination or "://" in destination or destination.startswith("mailto:"):
                continue
            if not codexicon.checked_path(root, destination).exists():
                raise ValueError(f"{relative} refers to a missing path: {destination}")


def smoke() -> None:
    with TemporaryDirectory(prefix="codexicon-starter-check-") as temporary:
        root = Path(temporary)
        (root / "SPEC.md").write_text(CONTRACT, encoding="utf-8")
        (root / "TASKS.md").write_text(REGISTER, encoding="utf-8")
        _, rows, _, _ = codexicon.task_rows(root)
        selection = codexicon.select_runnable_task(rows)
        if selection.outcome != codexicon.QUEUE_READY or (selection.task or {}).get("id") != "T-001":
            raise ValueError("disposable task selector did not return READY for T-001")
        if (root / "TASKS.md").read_text(encoding="utf-8") != REGISTER:
            raise ValueError("task selection changed its input register")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("check", choices=("lint", "test"))
    args = parser.parse_args()
    try:
        if args.check == "lint":
            lint(ROOT)
        else:
            smoke()
    except (OSError, ValueError) as exc:
        parser.exit(1, f"[starter] {args.check} failed: {exc}\n")
    print(f"[starter] {args.check} passed for the pre-init harness")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
