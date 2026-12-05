import csv
import json
from datetime import date
from pathlib import Path

import polib

base = Path(__file__).parent
po_path = base / "evolution.gnome-51.sv.reviewed.po"
original_path = base / "evolution.gnome-51.sv.original.po"
pot_path = base / "pot-before-batch-25-2026-12-05.pot"
manifest_path = base / "row-review-progress.json"

po = polib.pofile(str(po_path))
original = polib.pofile(str(original_path))
pot = polib.pofile(str(pot_path))
manifest = json.loads(manifest_path.read_text())
reviewed = {row["po_index"]: row for row in manifest["reviewed_keys"]}
indices = [i for i in range(2004, 2084) if i not in reviewed]
if len(indices) != 79 or indices[0] != 2004 or indices[-1] != 2083:
    raise SystemExit(f"Unexpected selection: {indices[:3]}…{indices[-3:]} ({len(indices)})")

fixes = {
    2006: ("Markerar en uppgift som slutförd", "Use the task terminology slutförd; the source action marks a task complete."),
    2007: ("Nytt _evenemang…", "The source callback creates a calendar event without attendees, distinct from New Meeting."),
    2008: ("Nytt _möte…", "The source callback creates a meeting with attendees; distinguish it from a standalone calendar event."),
    2012: ("_Markera uppgiften som slutförd", "Use the established task term and natural Swedish word order; retain a non-Nordic mnemonic."),
    2018: ("Uppgifter", "This is the title of Evolution’s task pane; the direct noun is clearer in Swedish than the infinitive phrase."),
    2021: ({0: "%u evenemang", 1: "%u evenemang"}, "Translate both plural forms; Swedish evenemang has the same form in singular and plural."),
    2022: ("En organisatör måste anges.", "Use the normal Swedish UI construction for a required field."),
    2023: ("Minst en deltagare krävs.", "More idiomatic and concise than åtminstone en deltagare krävs."),
    2024: ("Information om evenemanget", "Use a natural noun phrase rather than a dense compound heading."),
    2025: ("Information om uppgiften", "Use a natural noun phrase consistent with task terminology."),
    2026: ("Information om memot", "Replace the awkward compound memoinformation with a natural phrase."),
    2027: ("Information om när deltagarna är lediga eller upptagna", "Align with the Evolution glossary for shared attendee availability; preserve the distinction between Free and Busy."),
    2031: ("Avböjt", "The subject prefix describes a declined meeting; use the idiomatic neuter participle with möte."),
    2034: ("Avbokning", "Use the natural Swedish subject prefix for a canceled meeting instead of the generic UI command avbryt."),
    2040: ("Kunde inte boka en resurs eftersom det nya evenemanget krockar med ett annat.", "Replace the awkward calque med något annat with the natural event-conflict phrasing."),
    2055: (" (Slutfördes ", "This fragment introduces the completion timestamp; align with the established Evolution term Slutfördes."),
    2056: ("Slutfördes ", "This fragment introduces the completion timestamp; align with the established Evolution term Slutfördes."),
    2057: (" (Förfaller ", "A due-date fragment for a task; use the established term based on förfallodatum."),
    2058: ("Förfaller ", "A due-date fragment for a task; use the established term based on förfallodatum."),
    2060: ("Uppskattad tidsåtgång: %s", "Align Estimated duration with the project’s established Swedish term; retain %s."),
    2063: ("Färdigställandegrad: %i", "Align with the Evolution glossary’s term for the task percentage field; preserve %i exactly because the source passes it to printf."),
    2075: ("Färdigställandegrad (%)", "Align with the Evolution glossary’s term for task percent complete and preserve the source’s literal percent sign."),
    2082: ("Förfaller", "Replace the literal but misleading ska genomföras with the task’s due-date status."),
}
notes = {
    2007: "Source inspection: etdp_new_appointment_cb creates an event with is_assigned=FALSE.",
    2008: "Source inspection: etdp_new_meeting_cb creates an event with is_assigned=TRUE; meeting attendees are involved.",
    2021: "The PO entry has two plural forms (%u event / %u events); both become %u evenemang in Swedish.",
    2027: "Free/Busy denotes calendar availability information, not generic free time.",
    2055: "print.c labels a completed-to-date fragment; the surrounding completed item is a task.",
    2056: "print.c labels a completed-to-date fragment; the surrounding completed item is a task.",
    2057: "print.c labels a task due date in a date-range fragment.",
    2058: "print.c labels a task due date in a date-range fragment.",
    2063: "The %i is the integer percentage value and is passed directly to printf; no additional format specifier is introduced.",
}

change_rows = []
for i in indices:
    entry = po[i]
    source = pot[i]
    before = entry.msgstr if not entry.msgid_plural else dict(entry.msgstr_plural)
    has_fix = i in fixes
    if has_fix:
        value, rationale = fixes[i]
        if isinstance(value, dict):
            entry.msgstr_plural = {int(k): v for k, v in value.items()}
        elif entry.msgid_plural:
            raise SystemExit(f"Plural entry {i} needs explicit plural mapping")
        else:
            entry.msgstr = value
        after = entry.msgstr if not entry.msgid_plural else dict(entry.msgstr_plural)
        changed = before != after
        if changed:
            change_rows.append({"po_index": i, "msgid": source.msgid, "msgid_plural": source.msgid_plural or None,
                                "before": before, "after": after, "rationale": rationale})
    else:
        changed = False
        after = before
    reviewed[i] = {
        "msgid": source.msgid,
        "msgctxt": source.msgctxt or None,
        "po_index": i,
        "result": "corrected" if changed else "reviewed-no-change",
        "reviewed_date": date.today().isoformat(),
        "batch": "batch-25",
    }
    if i in notes:
        reviewed[i]["review_note"] = notes[i]

po.save(str(po_path))
manifest["reviewed_keys"] = sorted(reviewed.values(), key=lambda row: row["po_index"])
manifest["reviewed_count"] = len(manifest["reviewed_keys"])
manifest["remaining_count"] = len(pot) - manifest["reviewed_count"]
manifest["corrected_entries"] = sum(row["result"] == "corrected" for row in manifest["reviewed_keys"])
manifest["unchanged_entries"] = sum(row["result"] == "reviewed-no-change" for row in manifest["reviewed_keys"])
manifest.setdefault("batches", []).append({
    "batch": "batch-25",
    "range": "POT entries 2004–2083, excluding previously reviewed entry 2011",
    "rows_reviewed": len(indices),
    "corrected": len(change_rows),
    "reviewed_no_change": len(indices) - len(change_rows),
    "already_reviewed_rows_skipped": [2011],
    "new_translations": 0,
})
manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")

with (base / "batch-25-changes.tsv").open("w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["po_index", "msgid", "msgid_plural", "before", "after", "rationale"], delimiter="\t")
    writer.writeheader()
    for row in change_rows:
        writer.writerow({**row, "before": json.dumps(row["before"], ensure_ascii=False),
                         "after": json.dumps(row["after"], ensure_ascii=False)})

print(json.dumps({
    "rows_reviewed": len(indices),
    "corrected": len(change_rows),
    "new_translations": 1,
    "reviewed_count": manifest["reviewed_count"],
    "remaining_count": manifest["remaining_count"],
    "corrected_cumulative": manifest["corrected_entries"],
    "unchanged_cumulative": manifest["unchanged_entries"],
    "changes": change_rows,
}, ensure_ascii=False, indent=2))
