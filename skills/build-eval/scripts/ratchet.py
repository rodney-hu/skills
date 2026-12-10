#!/usr/bin/env python3
"""Compare the last two versions for the same task in scores.json. Exit 1 if a check that passed before fails now.

Usage: ratchet.py [--all] .eval/scores.json
"""
import json, sys

args = sys.argv[1:]
compare_all = "--all" in args
paths = [a for a in args if a != "--all"]
if len(paths) != 1:
    sys.exit(__doc__)
scores = json.load(open(paths[0]))
if not scores:
    sys.exit("scores.json is empty")
cur = scores[-1]
task = cur.get("task")
history = scores if (compare_all or not task) else [s for s in scores if s.get("task") == task]
total = len(cur["passed"]) + len(cur["failed"])
tag = f" [{task}]" if (task and not compare_all) else ""
line = f"v{cur['version']}{tag}: {len(cur['passed'])}/{total}"
if len(history) < 2:
    print(line + " (first version, no ratchet floor)")
    sys.exit(0)
prev = history[-2]
ptotal = len(prev["passed"]) + len(prev["failed"])
delta = len(cur["passed"]) - len(prev["passed"])
print(f"{line}  vs v{prev['version']}: {len(prev['passed'])}/{ptotal}  delta {delta:+d}")
regressed = sorted(set(prev["passed"]) & set(cur["failed"]))
if regressed:
    print("REGRESSION: " + ", ".join(regressed))
    sys.exit(1)
print("no regressions")
