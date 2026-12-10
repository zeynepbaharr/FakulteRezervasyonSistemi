"""Gate the two course coverage targets separately, without using combined coverage."""
import json
import sys

totals = json.load(open(sys.argv[1], encoding="utf-8"))["totals"]
ratios = {}
for label, covered, total, target in [
    ("Statement (executable lines)", "covered_lines", "num_statements", .8),
    ("Branch", "covered_branches", "num_branches", .7),
]:
    denominator = totals[total]
    ratio = totals[covered] / denominator if denominator else None
    ratios[label] = ratio
    print(f"{label}: {totals[covered]}/{denominator} ({ratio:.2%})" if ratio is not None else f"{label}: N/A")
    if ratio is not None and ratio < target:
        raise SystemExit(f"{label} target {target:.0%} not reached")
