"""Audit saved gettext catalogs for missing CLI flags and numeric literals."""
import json
import re
import sys
from pathlib import Path
import polib

root = Path(sys.argv[1])
report = {}
for path in sorted(root.glob("*.po")):
    entries = [e for e in polib.pofile(str(path)) if e.msgctxt and not e.obsolete]
    flags = r"(?<![\w-])--[a-z][a-z0-9-]*"
    numbers = r"(?<![A-Za-z0-9])\d+(?:\.\d+)*(?![A-Za-z0-9])"
    report[path.stem] = {
        "entries": len(entries),
        "missing_flag_entries": sum(bool(set(re.findall(flags,e.msgid))-set(re.findall(flags,e.msgstr))) for e in entries),
        "numeric_candidates": sum(bool(set(re.findall(numbers,e.msgid))-set(re.findall(numbers,e.msgstr))) for e in entries),
    }
print(json.dumps(report, ensure_ascii=False, indent=2))
