import csv
import json
from datetime import date
from pathlib import Path

import polib

base = Path(__file__).parent
po_path = base / "evolution.gnome-51.sv.reviewed.po"
pot_path = base / "pot-before-batch-26-2026-12-05.pot"
manifest_path = base / "row-review-progress.json"
po = polib.pofile(str(po_path))
pot = polib.pofile(str(pot_path))
manifest = json.loads(manifest_path.read_text())
reviewed = {row["po_index"]: row for row in manifest["reviewed_keys"]}
indices = [i for i in range(2084, 2164) if i not in reviewed]
if len(indices) != 80 or indices[0] != 2084 or indices[-1] != 2163:
    raise SystemExit(f"Unexpected selection: {indices[:3]}…{indices[-3:]} ({len(indices)})")

# These fixes follow the PO comments and the exact code paths in
# src/calendar/importers/icalendar-importer.c.
fixes = {
    2085: ("Evenemang och möten", "This importer category is all VEVENT calendar items, including meetings; use the established Evolution term evenemang and distinguish attendee meetings."),
    2098: ("Möte", "The source selects this label for a VEVENT with attendees; Evolution terminology uses möte, not sammanträde."),
    2113: ("Förfaller", "The PO comment identifies this as the time by which a task should be finished; use the established Evolution due-date term."),
    2097: ("Evolution-kalenderns intelligenta importör", "Add the Swedish hyphen in a compound beginning with the product name Evolution."),
}

change_rows = []
for i in indices:
    entry, source = po[i], pot[i]
    before = entry.msgstr if not entry.msgid_plural else dict(entry.msgstr_plural)
    changed = False
    rationale = ""
    if i in fixes:
        value, rationale = fixes[i]
        if entry.msgid_plural:
            raise SystemExit(f"Plural entry {i} needs explicit plural mapping")
        entry.msgstr = value
        changed = before != entry.msgstr
    after = entry.msgstr if not entry.msgid_plural else dict(entry.msgstr_plural)
    reviewed[i] = {
        "msgid": source.msgid,
        "msgctxt": source.msgctxt or None,
        "po_index": i,
        "result": "corrected" if changed else "reviewed-no-change",
        "reviewed_date": date.today().isoformat(),
        "batch": "batch-26",
    }
    if rationale:
        reviewed[i]["review_note"] = rationale
    if changed:
        change_rows.append({"po_index": i, "msgid": source.msgid, "msgctxt": source.msgctxt or None,
                            "before": before, "after": after, "rationale": rationale})

po.save(str(po_path))
manifest["reviewed_keys"] = sorted(reviewed.values(), key=lambda row: row["po_index"])
manifest["reviewed_count"] = len(manifest["reviewed_keys"])
manifest["remaining_count"] = len(pot) - manifest["reviewed_count"]
manifest["corrected_entries"] = sum(row["result"] == "corrected" for row in manifest["reviewed_keys"])
manifest["unchanged_entries"] = sum(row["result"] == "reviewed-no-change" for row in manifest["reviewed_keys"])
manifest["batches"].append({
    "batch": "batch-26",
    "range": "POT entries 2084–2163",
    "rows_reviewed": len(indices),
    "corrected": len(change_rows),
    "reviewed_no_change": len(indices) - len(change_rows),
    "already_reviewed_rows_skipped": [],
    "new_translations": 0,
})
manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")

with (base / "batch-26-changes.tsv").open("w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["po_index", "msgid", "msgctxt", "before", "after", "rationale"], delimiter="\t")
    writer.writeheader()
    for row in change_rows:
        writer.writerow({**row, "before": json.dumps(row["before"], ensure_ascii=False),
                         "after": json.dumps(row["after"], ensure_ascii=False)})

print(json.dumps({
    "rows_reviewed": len(indices),
    "corrected": len(change_rows),
    "new_translations": 0,
    "reviewed_no_change": len(indices) - len(change_rows),
    "reviewed_count": manifest["reviewed_count"],
    "remaining_count": manifest["remaining_count"],
    "corrected_cumulative": manifest["corrected_entries"],
    "unchanged_cumulative": manifest["unchanged_entries"],
    "changes": change_rows,
}, ensure_ascii=False, indent=2))
