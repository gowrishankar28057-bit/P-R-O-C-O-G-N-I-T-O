"""Compile disabled design candidates with RE2; never substitute a different engine."""

import json
from pathlib import Path

import re2

root = Path(__file__).resolve().parents[1]
rules = json.loads((root / "policies/sensitivity/rule_candidates.json").read_text(encoding="utf-8"))
for rule in rules["candidates"]:
    expression = re2.compile(rule["pattern"])
    for candidate in rule["synthetic_matches"]:
        if expression.fullmatch(candidate) is None:
            raise ValueError(f"Design match failed for {rule['id']}")
    for candidate in rule["synthetic_nonmatches"]:
        if expression.fullmatch(candidate) is not None:
            raise ValueError(f"Design nonmatch failed for {rule['id']}")
print(f"Compiled and checked {len(rules['candidates'])} RE2 design candidates; not a classifier.")
