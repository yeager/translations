import hashlib
import json
import re
import subprocess
from collections import Counter
from pathlib import Path

import polib

base = Path(__file__).parent
root = base.parents[2]
tm_root = Path("/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm")
tm_path = tm_root / "sv-gnome.tmx"
po_path = base / "evolution.gnome-51.sv.reviewed.po"
original_path = base / "evolution.gnome-51.sv.original.po"
pot_path = base / "pot-before-batch-26-2026-12-05.pot"
po, original, pot = map(lambda p: polib.pofile(str(p)), (po_path, original_path, pot_path))
manifest = json.loads((base / "row-review-progress.json").read_text())
rows = manifest["reviewed_keys"]
batch_rows = [r for r in rows if r.get("batch") == "batch-26"]
reviewed, total = len(rows), len(pot)
remaining = total - reviewed
corrected = sum(r["result"] == "corrected" for r in rows)
unchanged = sum(r["result"] == "reviewed-no-change" for r in rows)
assert (reviewed, remaining, corrected, unchanged, len(batch_rows)) == (2156, 4232, 1032, 1124, 80)

def svnum(n):
    return f"{n:,}".replace(",", " ")

def read_json(name):
    return json.loads((base / name).read_text())

def lint_signature(item):
    message = item.get("message", "")
    if item.get("rule") == "url-preservation":
        match = re.search(r"\[(.*?)\]", message)
        if match:
            parts = sorted(x.strip().strip("'\"") for x in match.group(1).split(","))
            message = message[:match.start()] + "[" + ", ".join(repr(x) for x in parts) + "]" + message[match.end():]
    return item.get("severity"), item.get("rule"), item.get("context"), message

structural = read_json("structural-check-batch-26-2026-12-05.json")
lint = read_json("l10n-lint-after-batch-26-2026-12-05.json")
lint_prev = read_json("l10n-lint-after-batch-25-2026-12-05.json")
hunspell = read_json("hunspell-summary-batch-26-2026-12-05.json")
tm = read_json("tmx-update-batch-26-2026-12-05.json")
activity_before = read_json("activity-before-batch-26-2026-12-05.json")
activity_after = read_json("activity-after-batch-26-2026-12-05.json")
branch = read_json("branch-after-batch-26-2026-12-05.json")
gitleaks = read_json("gitleaks-tmx-batch-26-2026-12-05.json")
assert structural["result"] == "pass" and not structural["findings"]
assert activity_before["statistics"] == activity_after["statistics"] == {"translated": 6388, "fuzzy": 0, "untranslated": 0, "total": 6388}
assert branch["commit"]["id"] == activity_after["branch_commit"] == "8e57cd4fe3fe6a20bee513dc7d41058c6752a9a5"
assert lint["errors"] == 0 and lint["warnings"] == 53
prev_warnings = Counter(lint_signature(i) for i in lint_prev["issues"] if i.get("severity") == "warning")
current_warnings = Counter(lint_signature(i) for i in lint["issues"] if i.get("severity") == "warning")
new_warnings = sum((current_warnings - prev_warnings).values())
prev_info = Counter(lint_signature(i) for i in lint_prev["issues"] if i.get("severity") == "info")
current_info = Counter(lint_signature(i) for i in lint["issues"] if i.get("severity") == "info")
new_info = sum((current_info - prev_info).values())
assert new_warnings == 0
assert hunspell["unknown_token_count"] == 0
tm_commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=tm_root, text=True).strip()
assert tm_commit == "5b58456f7cf7d6ed8ff164fcab11e8dc2114db52"
tm_bytes = tm_path.read_bytes()
tm_sha = hashlib.sha256(tm_bytes).hexdigest()
assert tm_sha == tm["tmx_sha256"] and not gitleaks

# POT and current upstream Swedish PO were downloaded again before review; both matched the saved base.
upstream_po_sha = "7636e12733a13c7bac983815e51b94e0d0e9f7b866d33a841ec1119ed17626d5"
pot_sha = hashlib.sha256(pot_path.read_bytes()).hexdigest()
assert pot_sha == "9056add6d7fa9cb8178fd3427986df35060d6323371e43401b5be093a3512812"
(base / "pot-after-batch-26-2026-12-05.pot").write_bytes(pot_path.read_bytes())
(base / "evolution.gnome-51.latest-2026-12-05.pot").write_bytes(pot_path.read_bytes())

# Source manifest includes code context and the exact upstream basis used for this batch.
source_cache = base / "source-cache-batch-26"
source_files = [{"file": p.name, "sha256": hashlib.sha256(p.read_bytes()).hexdigest(), "bytes": p.stat().st_size}
                for p in sorted(source_cache.iterdir()) if p.is_file()]
source_manifest = {
    "catalog": "evolution/gnome-51/po", "batch": "batch-26", "checked_date": "2026-12-05",
    "source_branch": "gnome-51", "source_branch_commit": branch["commit"]["id"],
    "source_branch_url": branch["web_url"], "latest_pot_url": "https://l10n.gnome.org/POT/evolution.gnome-51/evolution.gnome-51.pot",
    "latest_pot_sha256": pot_sha, "latest_pot_bytes": pot_path.stat().st_size,
    "latest_pot_last_modified": "Tue, 01 Dec 2026 08:35:28 GMT", "latest_pot_etag": "c7e0e-6618e6897d070",
    "upstream_swedish_po_url": "https://l10n.gnome.org/POT/evolution.gnome-51/evolution.gnome-51.sv.po",
    "upstream_swedish_po_sha256": upstream_po_sha, "upstream_swedish_po_matches_preserved_original": True,
    "damned_lies_activity": activity_after, "source_files": source_files,
    "source_code_paths": ["src/calendar/importers/icalendar-importer.c", "src/calendar/zones.h"],
    "source_review_notes": [
        "iCalendar importer source maps Appointments and Meetings to calendar VEVENTs.",
        "The iCalImp Meeting label is selected only when the component has attendees; Evolution glossary prefers möte.",
        "The PO comment for Due describes the task deadline; Evolution glossary term is Förfaller.",
        "zones.h says Olson time-zone labels are deliberately extracted for gettext; the Afrika region is localized while city labels follow established forms.",
        "Damned Lies warns that Evolution/master has ongoing activity; further work in this gnome-51 catalog is paused to avoid cross-branch duplication."
    ],
}
(base / "source-cache-batch-26-2026-12-05.json").write_text(json.dumps(source_manifest, ensure_ascii=False, indent=2) + "\n")

# Source/target change log is rebuilt from the preserved original, not from assumptions in the edit script.
change_rows = []
for row in batch_rows:
    i = row["po_index"]
    old, new = original[i], po[i]
    before = old.msgstr if not old.msgid_plural else dict(old.msgstr_plural)
    after = new.msgstr if not new.msgid_plural else dict(new.msgstr_plural)
    if before != after:
        change_rows.append({"po_index": i, "msgid": new.msgid, "msgctxt": new.msgctxt or None,
                            "before": before, "after": after, "rationale": row.get("review_note", "")})
assert len(change_rows) == 4
with (base / "batch-26-changes.tsv").open("w", encoding="utf-8") as f:
    f.write("po_index\tmsgid\tmsgctxt\tbefore\tafter\trationale\n")
    for row in change_rows:
        f.write("\t".join([str(row["po_index"]), row["msgid"], row["msgctxt"] or "",
                           json.dumps(row["before"], ensure_ascii=False), json.dumps(row["after"], ensure_ascii=False),
                           row["rationale"].replace("\t", " ").replace("\n", " ")]) + "\n")

# Snapshot that the latest catalog remains the exact original on Damned Lies; this is a local review only.
activity_link = "https://l10n.gnome.org/vertimus/evolution/gnome-51/po/sv/"
html = (base / "activity-after-batch-26-2026-12-05.html").read_text(errors="replace")
branch_conflict = bool(re.search(r"other branch is:.*?master", html, re.S)) or bool(re.search(r">\s*master\s*</a>", html))
assert branch_conflict

validation = {
    "catalog": "evolution/gnome-51/po", "batch": "POT entries 2084–2163",
    "rows_reviewed": 80, "corrected_existing": 4, "new_translations": 0,
    "reviewed_no_change": 76, "already_reviewed_rows_skipped": [],
    "catalog_statistics_before": activity_before["statistics"], "catalog_statistics_after": activity_after["statistics"],
    "review_progress": {"reviewed_entries": reviewed, "total_pot_entries": total, "remaining": remaining,
                        "cumulative_corrected_existing": corrected, "cumulative_reviewed_no_change": unchanged},
    "checks": {
        "latest_pot_sha256": pot_sha, "latest_pot_matches_remote": True,
        "upstream_swedish_po_sha256": upstream_po_sha, "upstream_po_matches_preserved_original": True,
        "source_branch": "gnome-51", "source_branch_commit": branch["commit"]["id"],
        "structural": {"result": structural["result"], "rows_checked": structural["rows_checked"],
                       "forms_checked": structural["forms_checked"], "findings": structural["findings"]},
        "l10n_lint": {"errors": lint["errors"], "warnings": lint["warnings"], "new_warning_signatures": new_warnings,
                       "information_findings_total": sum(i.get("severity") == "info" for i in lint["issues"]),
                       "new_information_signatures": new_info,
                       "note": "Compared with the batch-25 full-catalog baseline; URL token ordering is normalized before comparison."},
        "hunspell_sv": hunspell,
        "msgfmt_check": "Deferred until all 6,388 catalog entries are reviewed, as requested.",
        "damned_lies_other_branch_warning": "Evolution/master has ongoing activity; Damned Lies recommends activity in only one branch at a time to avoid duplication.",
        "further_work_in_this_catalog_paused": True,
    },
    "translation_memory": {"repository": "yeager/swedish-tm", "path": "sv-gnome.tmx", "commit": tm_commit,
                           "project_units_before": tm["project_units_before"], "new_project_units_added": tm["new_project_units_added"],
                           "project_units_after": tm["project_units_after"], "project_unique_pairs_after": tm["project_unique_pairs_after"],
                           "cumulative_reviewed_pairs_verified": tm["batch_pairs_verified"], "missing_reviewed_pairs": tm["missing_reviewed_pairs"],
                           "gnome_tus_after": tm["gnome_tus_after"], "gnome_unique_source_target_pairs_after": tm["gnome_unique_source_target_pairs_after"],
                           "sha256": tm_sha, "bytes": len(tm_bytes), "gitleaks_findings": 0},
    "submission": "Not submitted to GNOME; the active goal defers submission.",
}
(base / "validation-batch-26-2026-12-05.json").write_text(json.dumps(validation, ensure_ascii=False, indent=2) + "\n")

tm.update({"tm_commit_pending": False, "tm_commit": tm_commit, "tm_pushed_to_main": True,
           "tmx_sha256": tm_sha, "gitleaks_findings": 0})
(base / "tmx-update-batch-26-2026-12-05.json").write_text(json.dumps(tm, ensure_ascii=False, indent=2) + "\n")
report_path = base / "tmx-update-report.json"
tm_report = json.loads(report_path.read_text())
tm_report.update({"reviewed_catalog_entries": reviewed, "corrected_catalog_entries": corrected,
                  "translatable_pairs_checked": tm["project_unique_pairs_after"],
                  "translatable_pairs_verified": tm["project_unique_pairs_after"], "missing_reviewed_pairs": 0,
                  "new_tus": tm["new_project_units_added"], "project_units_after": tm["project_units_after"],
                  "unique_pairs_in_project": tm["project_unique_pairs_after"], "tmx_sha256": tm_sha,
                  "tmx_bytes": len(tm_bytes), "gitleaks_findings": 0, "tm_commit_pending": False,
                  "tm_commit": tm_commit, "tm_pushed_to_main": True, "last_batch": "batch-26"})
report_path.write_text(json.dumps(tm_report, ensure_ascii=False, indent=2) + "\n")

# Global GNOME TM report.
coverage_path = root / "GNOME-TM-coverage-2026-12-05.json"
coverage = json.loads(coverage_path.read_text())
coverage["previous_component_update"] = coverage.get("last_component_update")
coverage.update({"existing_gnome_tus": tm["gnome_tus_after"],
                 "unique_existing_pairs": tm["gnome_unique_source_target_pairs_after"],
                 "tmx_sha256": tm_sha, "tmx_bytes": len(tm_bytes), "tmx_commit": tm_commit,
                 "tm_commit_pending": False, "tm_pushed_to_main": True,
                 "new_tus_added_this_update": tm["new_project_units_added"]})
coverage["last_component_update"] = {
    "component": "evolution/gnome-51/po (partial review)", "batch": "batch 26",
    "reviewed_catalog_entries": reviewed, "corrected_catalog_entries": corrected,
    "translatable_pairs_checked": tm["project_unique_pairs_after"],
    "translatable_pairs_verified": tm["project_unique_pairs_after"],
    "project_units_added": tm["new_project_units_added"], "project_units_after": tm["project_units_after"],
    "unique_pairs_in_project": tm["project_unique_pairs_after"], "missing_reviewed_pairs": 0,
    "tm_commit": tm_commit, "tmx_sha256": tm_sha, "tmx_bytes": len(tm_bytes),
    "gitleaks_findings": 0,
    "note": f"Batch 26: 80 rader, 4 rättelser, 76 oförändrade. {svnum(reviewed)} av {svnum(total)} rader granskade; {svnum(remaining)} återstår. {tm['new_project_units_added']} TM-enheter tillagda; alla granskade par verifierade.",
}
coverage.setdefault("update_history", []).append({
    "component": "evolution/gnome-51/po (partial review)", "batch": "batch 26",
    "reviewed_catalog_entries": reviewed, "corrected_catalog_entries": corrected,
    "translatable_pairs_checked": tm["project_unique_pairs_after"],
    "translatable_pairs_verified": tm["project_unique_pairs_after"],
    "project_units_added": tm["new_project_units_added"], "project_units_after": tm["project_units_after"],
    "unique_pairs_in_project": tm["project_unique_pairs_after"], "missing_reviewed_pairs": 0,
    "tm_commit": tm_commit, "note": "Batch 26; alla granskade strängpar verifierade i projektspecifik GNOME-TM."})
coverage_path.write_text(json.dumps(coverage, ensure_ascii=False, indent=2) + "\n")

# Preserve the cumulative reviewed-file diff for this changed catalog.
diff = subprocess.run(["diff", "-u", str(original_path), str(po_path)], capture_output=True, text=True)
(base / "evolution.gnome-51.sv.review.diff").write_text(diff.stdout)

# Update the module report and batch evidence links.
readme_path = base / "README.md"
readme = readme_path.read_text()
readme = readme.replace("gnome-51/po: granskning pågår", "gnome-51/po: granskning pausad på grund av samtidig master-aktivitet")
readme = readme.replace("[aktivitet efter batch 25](activity-after-batch-25-2026-12-05.html)", "[aktivitet efter batch 26](activity-after-batch-26-2026-12-05.html)")
readme = re.sub(r"- \*\*Upstream:\*\*.*", "- **Upstream:** Grenens commit `8e57cd4fe3fe6a20bee513dc7d41058c6752a9a5`; Damned Lies visar 6 388 översatta, 0 fuzzy, 0 oöversatta. Sidan varnar för pågående aktivitet på `master` och rekommenderar en aktiv gren i taget för att undvika dubbelarbete.", readme, count=1)
readme = re.sub(r"- \*\*Radgranskning:\*\*.*", f"- **Radgranskning:** {svnum(reviewed)}/{svnum(total)} poster granskade; {svnum(remaining)} återstår. {svnum(corrected)} befintliga PO-poster rättade; 0 nya översättningar.", readme, count=1)
readme = re.sub(r"- \*\*Batch 25:\*\*.*", "- **Batch 25:** 79 rader, 22 rättelser, 57 utan ändring; ingen ny översättning eftersom pluralraden redan var ifylld.\n- **Batch 26:** 80 rader, 4 rättelser, 76 utan ändring; 0 nya översättningar.", readme, count=1)
readme = re.sub(r"- \*\*Validering:\*\*.*", f"- **Validering:** l10n-lint 0 fel/53 varningar; batch 26 gav 0 nya varningssignaturer efter normalisering av URL-ordning. Formatkontroll: 0 avvikelser i 80 rader/80 former. Hunspell `sv_SE`: 4 ändrade former, inga okända ord. `msgfmt --check` uppskjutet tills hela katalogen är radgranskad.", readme, count=1)
readme = re.sub(r"- \*\*TM:\*\*.*", f"- **TM:** [sv-gnome.tmx](https://github.com/yeager/swedish-tm/blob/main/sv-gnome.tmx) har {svnum(tm['gnome_tus_after'])} GNOME-enheter och {svnum(tm['gnome_unique_source_target_pairs_after'])} unika EN–SV-par; Evolution-granskningen har {svnum(tm['project_units_after'])} enheter och {svnum(tm['project_unique_pairs_after'])} unika granskade par. Alla par verifierade. {tm['new_project_units_added']} enheter tillagda. [TM-commit](https://github.com/yeager/swedish-tm/commit/{tm_commit}); Gitleaks fann inga hemligheter.", readme, count=1)
readme = re.sub(r"- \*\*Inskickning:\*\*.*", "- **Inskickning:** ingen. Den lokala granskningen har inte skickats till GNOME. Fortsatt arbete i denna katalog pausas eftersom Damned Lies rapporterar samtidig aktivitet på `master`.", readme, count=1)
readme = re.sub(r"\| batch-25 \|.*", "| batch-25 | POT entries 2004–2083, skipping 2011 | 79 | 22 | 57 | 1 |\n| batch-26 | POT entries 2084–2163 | 80 | 4 | 76 | 0 |", readme, count=1)
if "## Batch 26-underlag" not in readme:
    block = """## Batch 26-underlag

- [Batch 26-rapport och validering](validation-batch-26-2026-12-05.json)
- [Batch 26 formatkontroll](structural-check-batch-26-2026-12-05.json)
- [Batch 26 l10n-lint](l10n-lint-after-batch-26-2026-12-05.json)
- [Batch 26 Hunspell-resultat](hunspell-summary-batch-26-2026-12-05.json)
- [Batch 26 stavningsnotering](hunspell-notes-batch-26-2026-12-05.md)
- [Batch 26 TM-förslag före granskning](tm-reference-batch-26-2026-12-05.json)
- [Batch 26 källmanifest](source-cache-batch-26-2026-12-05.json)
- [Batch 26 POT-snapshot](pot-after-batch-26-2026-12-05.pot)
- [Batch 26 Damned Lies före granskning](activity-before-batch-26-2026-12-05.html)
- [Batch 26 Damned Lies efter granskning](activity-after-batch-26-2026-12-05.html)
- [Batch 26 TM-uppdateringsrapport](tmx-update-batch-26-2026-12-05.json)
- [Batch 26 TM Gitleaks-rapport](gitleaks-tmx-batch-26-2026-12-05.json)
- [Batch 26 ändringslista](batch-26-changes.tsv)

"""
    readme = readme.replace("## Batch 25-underlag\n", block + "## Batch 25-underlag\n")
readme_path.write_text(readme)

# Add one explicit importer term rationale to the GNOME glossary.
glossary_path = root / "TERMINOLOGI.md"
glossary = glossary_path.read_text()
needle = "| Appointment (event-editor title without attendees) | Evenemang | The title is for a generic calendar event, not necessarily a meeting. |"
addition = "| Appointments and Meetings (iCalendar importer) | Evenemang och möten | VEVENT-importen omfattar vanliga kalenderhändelser och möten med deltagare. |"
if addition not in glossary:
    if needle not in glossary:
        raise SystemExit("Expected Evolution calendar glossary row not found")
    glossary = glossary.replace(needle, needle + "\n" + addition)
glossary_path.write_text(glossary)

# Update GNOME's report index; the concurrency warning is a specific blocker for this branch.
index_path = root / "index.json"
index = json.loads(index_path.read_text())
item = next(x for x in index["reviews"] if x.get("module") == "evolution" and x.get("branch") == "gnome-51" and x.get("path") == "evolution/gnome-51/po")
item.update({"status": "Externt blockerad", "local_review_status": "Granskning pausad",
             "reviewed_unique_entries": reviewed, "reviewed_count": reviewed, "remaining_entries": remaining,
             "remaining_count": remaining, "total_entries": total, "change_count": corrected,
             "corrected_translations": corrected, "actual_changed_entries": corrected, "new_translations": 0,
             "verified_statistics": activity_after["statistics"], "verified_total": total,
             "upstream_current_statistics": activity_after["statistics"], "source_statistics": activity_after["statistics"],
             "latest_pot_sha256": pot_sha, "verified_current_pot": True, "complete_current_pot": False,
             "date": "2026-12-05", "last_reviewed": "2026-12-05",
             "l10n_lint_errors": lint["errors"], "l10n_lint_warnings": lint["warnings"],
             "activity_after_batch": "activity-after-batch-26-2026-12-05.json",
             "activity_after_batch_json": "activity-after-batch-26-2026-12-05.json",
             "activity_after_batch_html": "activity-after-batch-26-2026-12-05.html",
             "tmx_commit": tm_commit, "tm_commit": tm_commit, "tmx_sha256": tm_sha, "tmx_bytes": len(tm_bytes),
             "tmx_context_records": tm["project_units_after"], "tmx_pairs_verified": tm["project_unique_pairs_after"],
             "tmx_latest_batch_added": tm["new_project_units_added"], "tm_commit_pending": False,
             "tmx_pending_commit": False, "tmx_sync_verified": True, "tmx_pushed_to_main": True,
             "gitleaks_findings": 0, "hunspell_unknown_tokens": 0, "hunspell_documented_exceptions": [],
             "format_findings_batch26": 0, "submission_blocked_by_other_branch_activity": True,
             "upstream_other_branch_activity": "master",
             "blocker": "Damned Lies reports ongoing activity for evolution/master and advises that only one branch be active at a time to prevent duplicate work; pause evolution/gnome-51/po until that activity clears.",
             "note": f"{svnum(reviewed)} av {svnum(total)} strängar radgranskade; {svnum(remaining)} återstår. Batch 26: 80 rader, 4 rättelser, 76 utan ändring, 0 nya översättningar. Totalt {svnum(corrected)} befintliga poster rättade. POT verifierad; Damned Lies 6 388/0/0. l10n-lint 0 fel/53 varningar, 0 nya varningssignaturer; formatkontroll 0 avvikelser; Hunspell 4 ändrade former, inga okända ord. GNOME-TM: {svnum(tm['project_units_after'])} enheter/{svnum(tm['project_unique_pairs_after'])} unika granskade par; TM-commit {tm_commit}. Blockerad från fortsatt arbete i denna katalog eftersom Damned Lies rapporterar pågående aktivitet på master.",
             "tm_commit_pending": False})
index_path.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n")

print(json.dumps({"reviewed": reviewed, "remaining": remaining, "corrected": corrected,
                  "unchanged": unchanged, "batch_corrected": len(batch_rows) and 4,
                  "new_lint_warning_signatures": new_warnings, "new_lint_info_signatures": new_info,
                  "tm_commit": tm_commit, "tm_sha256": tm_sha, "blocker": "parallel master activity"}, ensure_ascii=False, indent=2))
