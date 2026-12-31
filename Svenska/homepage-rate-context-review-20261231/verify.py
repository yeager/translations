#!/usr/bin/env python3
"""Rebuild and verify the Swedish working catalog from the recorded changes."""
import copy
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))

def flatten(obj, prefix=()):
    if isinstance(obj, dict):
        for key, value in obj.items():
            yield from flatten(value, prefix + (key,))
    else:
        yield prefix, obj

def placeholders(text):
    return sorted(re.findall(r"{{.*?}}", text))

source = dict(flatten(read("source-en.json")))
base = read("base-sv.json")
original = dict(flatten(base))
assert source.keys() == original.keys(), "Source and base keys differ"
result = copy.deepcopy(base)
seen = set()
for row in read("ledger.json"):
    path = tuple(row["key"].split("."))
    assert path not in seen, ("Duplicate key", path)
    seen.add(path)
    assert source[path] == row["source"], ("Source changed", path)
    assert original[path] == row["before"], ("Base changed", path)
    assert placeholders(row["source"]) == placeholders(row["after"]), ("Placeholder mismatch", path)
    node = result
    for part in path[:-1]:
        node = node[part]
    node[path[-1]] = row["after"]
assert result == read("sv-common.json"), "Output differs from ledger"
assert dict(flatten(result)).keys() == source.keys(), "Output keys differ"
print(f"Verified {len(seen)} changes across {len(source)} keys.")
