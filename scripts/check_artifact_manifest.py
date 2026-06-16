#!/usr/bin/env python3
"""Verify SHA-256 hashes in audit/artifact_manifest.csv."""

from __future__ import annotations

import csv
import hashlib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "audit" / "artifact_manifest.csv"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> None:
    with MANIFEST.open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))

    failures = []
    for row in rows:
        rel = row["path"]
        expected = row["sha256"]
        actual_path = ROOT / rel
        if not actual_path.exists():
            failures.append((rel, "missing", expected))
            continue
        actual = sha256(actual_path)
        if actual != expected:
            failures.append((rel, actual, expected))

    if failures:
        for rel, actual, expected in failures:
            print(f"Hash mismatch: {rel}: actual={actual} expected={expected}")
        raise SystemExit(1)

    print(f"Artifact manifest check passed for {len(rows)} files.")


if __name__ == "__main__":
    main()

