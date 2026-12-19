"""Weekly sums for the support report.

Usage: python3 -I sums.py <this-week numbers.csv> [last-week numbers.csv]

Prints the four report measures (and the change vs last week if given).
Averages are simple daily averages, not weighted by ticket count.
Blank cells are skipped; any measure with missing days is listed in a
"Note:" line after the table so the report can say so.
"""
import csv
import sys

SUMS = ["Tickets received", "Tickets closed"]
AVGS = ["Avg first reply (hours)", "Customer rating (out of 5)"]


def week(path):
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    n = len(rows)
    values = {}
    used = {}
    for k in SUMS + AVGS:
        cells = [r[k].strip() for r in rows if r[k].strip()]
        used[k] = len(cells)
        if k in SUMS:
            values[k] = sum(int(c) for c in cells)
        else:
            values[k] = sum(float(c) for c in cells) / len(cells) if cells else None
    return values, used, n


def fmt(v):
    if v is None:
        return "n/a"
    return str(v) if isinstance(v, int) else f"{v:.1f}"


def diff(a, b):
    if a is None or b is None:
        return "n/a"
    d = a - b
    return f"{d:+d}" if isinstance(d, int) else f"{d:+.1f}"


this, this_used, this_n = week(sys.argv[1])
last = week(sys.argv[2]) if len(sys.argv) > 2 else None

print("Measure | This week | Last week | Change")
for k, v in this.items():
    if last:
        print(f"{k} | {fmt(v)} | {fmt(last[0][k])} | {diff(v, last[0][k])}")
    else:
        print(f"{k} | {fmt(v)} | n/a | n/a")

for label, (used, n) in [("This week", (this_used, this_n))] + (
    [("Last week", (last[1], last[2]))] if last else []
):
    for k, u in used.items():
        if u < n:
            kind = "total" if k in SUMS else "average"
            print(f"Note: {label} {k} {kind} uses {u} of {n} days (blank cells skipped)")
