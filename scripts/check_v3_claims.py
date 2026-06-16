#!/usr/bin/env python3
"""Check the public V3 strict-evidence headline claims."""

from __future__ import annotations

import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def truthy(value: str | None) -> bool:
    return str(value).strip().lower() in {"1", "true", "yes"}


def rows(path: str) -> list[dict[str, str]]:
    with (ROOT / path).open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def count_truth(rows_: list[dict[str, str]], field: str) -> int:
    return sum(1 for r in rows_ if truthy(r.get(field)))


def main() -> None:
    controlled = rows("results/v3_strict/controlled_baseline_summary.csv")
    controlled_n = sum(int(float(r["n"])) for r in controlled)
    controlled_success = sum(int(float(r["strict_success"])) for r in controlled)

    final_hl = rows("results/v3_strict/final_hl_highn_summary.csv")
    final_success = count_truth(final_hl, "strict_success")

    historical = rows("results/v3_strict/historical_assisted_audit.csv")
    historical_raw = count_truth(historical, "raw_lift_hold_success")
    historical_support = count_truth(historical, "support_checked_success")
    historical_strict = count_truth(historical, "strict_success")

    param = rows("results/v3_strict/parameter_search_heldout_summary.csv")
    param_success = count_truth(param, "strict_success")

    print(f"V3 controlled baseline: {controlled_success}/{controlled_n} strict successes")
    print(f"V3 final-HL high-N: {final_success}/{len(final_hl)} strict successes")
    print(
        "Historical assisted: "
        f"{historical_raw}/{len(historical)} raw successes, "
        f"{historical_support}/{len(historical)} support successes, "
        f"{historical_strict}/{len(historical)} strict successes"
    )
    print(f"Parameter-search held-out: {param_success}/{len(param)} strict successes")

    assert controlled_n == 450 and controlled_success == 0
    assert len(final_hl) == 150 and final_success == 0
    assert len(historical) == 150 and historical_raw == 150 and historical_support == 150 and historical_strict == 0
    assert len(param) == 150 and param_success == 0
    print("V3 claim check passed.")


if __name__ == "__main__":
    main()

