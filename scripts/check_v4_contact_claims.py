#!/usr/bin/env python3
"""Check the public V4 contact-formation headline claims."""

from __future__ import annotations

import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def truthy(value: str | None) -> bool:
    return str(value).strip().lower() in {"1", "true", "yes"}


def count_module_success(path: str) -> tuple[int, int]:
    with (ROOT / path).open(newline="", encoding="utf-8-sig") as f:
        data = list(csv.DictReader(f))
    return sum(1 for row in data if truthy(row.get("module_gate_met"))), len(data)


def main() -> None:
    baseline_success, baseline_n = count_module_success(
        "results/v4_contact/v3_final_hl_baseline_contact_summary.csv"
    )
    naive_success, naive_n = count_module_success(
        "results/v4_contact/naive_contact_only_baseline_summary.csv"
    )
    v4_success, v4_n = count_module_success(
        "results/v4_contact/v4_topology_guided_contact_summary.csv"
    )

    print(f"V3 baseline: {baseline_success}/{baseline_n}")
    print(f"Naive contact-only: {naive_success}/{naive_n}")
    print(f"V4 topology-guided: {v4_success}/{v4_n}")

    assert baseline_n == 50 and baseline_success == 0
    assert naive_n == 50 and naive_success == 0
    assert v4_n == 50 and v4_success == 50
    print("Claim check passed.")


if __name__ == "__main__":
    main()

