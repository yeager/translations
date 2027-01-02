#!/usr/bin/env python3
"""Remove one known NUL run from a preserved journal into a new file."""
import argparse
import hashlib
import json
import re
from pathlib import Path


def recover(data, expected_hash, expected_length):
    if hashlib.sha256(data).hexdigest() != expected_hash:
        raise ValueError("Original hash differs")
    runs = list(re.finditer(b"\\x00+", data))
    if len(runs) != 1 or len(runs[0][0]) != expected_length:
        raise ValueError("Unexpected NUL pattern")
    run = runs[0]
    repaired = data[:run.start()] + data[run.end():]
    for line in repaired.splitlines():
        if not isinstance(json.loads(line), dict):
            raise ValueError("Invalid journal record")
    return repaired


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("original", type=Path)
    p.add_argument("output", type=Path)
    p.add_argument("--sha256", required=True)
    p.add_argument("--nul-length", type=int, required=True)
    a = p.parse_args()
    result = recover(a.original.read_bytes(), a.sha256, a.nul_length)
    with a.output.open("xb") as out:
        out.write(result)
