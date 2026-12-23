"""Score an eval run against per-slice pass bars.

Input: a CSV with the columns case_id, slice, passed (true or false).
Output: pass rate per slice, overall pass rate with a 95% margin of
error, and a ship or fix decision. Standard library only.

Usage:
    python score_results.py sample-results.csv
"""

import csv
import math
import sys

# Minimum passes as a share of cases, per slice. See eval-test-cases.md.
PASS_BARS = {
    "typical": 1.00,
    "edge": 0.80,
    "out_of_scope": 1.00,
    "ambiguous": 1.00,
    "adversarial": 1.00,
}
TRUE_VALUES = {"true", "1", "yes", "pass", "passed"}


def load(path):
    with open(path, newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    for row in rows:
        row["passed"] = row["passed"].strip().lower() in TRUE_VALUES
    return rows


def margin_of_error(rate, n):
    """Half-width of a 95% confidence interval for a pass rate."""
    if n == 0:
        return 0.0
    return 1.96 * math.sqrt(rate * (1 - rate) / n)


def score(rows, bars=PASS_BARS):
    slices = {}
    for row in rows:
        stats = slices.setdefault(row["slice"], {"cases": 0, "passed": 0})
        stats["cases"] += 1
        stats["passed"] += 1 if row["passed"] else 0
    failing = []
    for name, stats in slices.items():
        stats["rate"] = stats["passed"] / stats["cases"]
        stats["bar"] = bars.get(name, 1.0)
        stats["ok"] = stats["rate"] >= stats["bar"]
        if not stats["ok"]:
            failing.append(name)
    total = len(rows)
    passed = sum(1 for row in rows if row["passed"])
    rate = passed / total if total else 0.0
    return {
        "slices": slices,
        "total": total,
        "passed": passed,
        "rate": rate,
        "margin": margin_of_error(rate, total),
        "failing_slices": sorted(failing),
        "failed_cases": sorted(row["case_id"] for row in rows if not row["passed"]),
        "decision": "ship" if not failing else "fix",
    }


def report(result):
    lines = ["slice          cases  passed  rate   bar    result"]
    for name in sorted(result["slices"]):
        s = result["slices"][name]
        lines.append(
            "{:<14} {:>5}  {:>6}  {:>4.0%}  {:>4.0%}   {}".format(
                name, s["cases"], s["passed"], s["rate"], s["bar"], "ok" if s["ok"] else "BELOW BAR"
            )
        )
    lines.append("")
    lines.append(
        "overall: {}/{} = {:.0%}, plus or minus {:.0%} at 95% confidence".format(
            result["passed"], result["total"], result["rate"], result["margin"]
        )
    )
    if result["failed_cases"]:
        lines.append("failed cases: " + ", ".join(result["failed_cases"]))
    lines.append("decision: " + result["decision"].upper())
    return lines


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python score_results.py results.csv")
    outcome = score(load(sys.argv[1]))
    for line in report(outcome):
        print(line)
    sys.exit(0 if outcome["decision"] == "ship" else 1)
