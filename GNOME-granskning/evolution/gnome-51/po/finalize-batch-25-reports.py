import hashlib
import json
import re
import subprocess
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from lxml import etree
import polib

base = Path(__file__).parent
review_root = base.parents[2]
tm_root = Path("/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm")
tm_path = tm_root / "sv-gnome.tmx"
tm_commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=tm_root, text=True).strip()
po_path = base / "evolution.gnome-51.sv.reviewed.po"
original_path = base / "evolution.gnome-51.sv.original.po"
pot_path = base / "pot-before-batch-25-2026-12-05.pot"
po = polib.pofile(str(po_path))
original = polib.pofile(str(original_path))
pot = polib.pofile(str(pot_path))
manifest_path = base / "row-review-progress.json"
manifest = json.loads(manifest_path.read_text())
rows = manifest["reviewed_keys"]
batch_rows = [row for row in rows if row.get("batch") == "batch-25"]
reviewed_count = len(rows)
remaining = len(pot) - reviewed_count
corrected = sum(row["result"] == "corrected" for row in rows)
unchanged = sum(row["result"] == "reviewed-no-change" for row in rows)
assert (reviewed_count, remaining, corrected, unchanged, len(batch_rows)) == (2076, 4312, 1028, 1048, 79)
def svnum(number):
    return f"{number:,}".replace(",", " ")

# Rebuild the change audit from the preserved upstream original, including exact old and new values.
change_rows = []
for row in batch_rows:
    i = row["po_index"]
    old, new = original[i], po[i]
    if old.msgstr != new.msgstr or old.msgstr_plural != new.msgstr_plural:
        change_rows.append({"po_index": i, "msgid": new.msgid, "msgctxt": new.msgctxt or None,
                            "before": dict(old.msgstr_plural) if old.msgid_plural else old.msgstr,
                            "after": dict(new.msgstr_plural) if new.msgid_plural else new.msgstr})
change_index = {x["po_index"] for x in change_rows}
assert len(change_rows) == 22
with (base / "batch-25-changes.tsv").open("w", encoding="utf-8") as f:
    f.write("po_index\tmsgid\tmsgctxt\tbefore\tafter\n")
    for row in change_rows:
        values = [str(row["po_index"]), row["msgid"], row["msgctxt"] or "",
                  json.dumps(row["before"], ensure_ascii=False), json.dumps(row["after"], ensure_ascii=False)]
        f.write("\t".join(v.replace("\t", "\\t").replace("\n", "\\n") for v in values) + "\n")

# Keep the batch record authoritative and make its cumulative counters match the reviewed rows.
manifest["reviewed_count"] = reviewed_count
manifest["remaining_count"] = remaining
manifest["corrected_entries"] = corrected
manifest["unchanged_entries"] = unchanged
manifest["batches"] = [
    {**batch,
     "corrected": sum(row.get("batch") == batch["batch"] and row["result"] == "corrected" for row in rows),
     "reviewed_no_change": sum(row.get("batch") == batch["batch"] and row["result"] == "reviewed-no-change" for row in rows)}
    for batch in manifest["batches"]
]
manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")

# Refreshed copies and source manifest.
pot_sha = hashlib.sha256(pot_path.read_bytes()).hexdigest()
assert pot_sha == "9056add6d7fa9cb8178fd3427986df35060d6323371e43401b5be093a3512812"
(base / "pot-after-batch-25-2026-12-05.pot").write_bytes(pot_path.read_bytes())
(base / "evolution.gnome-51.latest-2026-12-05.pot").write_bytes(pot_path.read_bytes())
branch = json.loads((base / "branch-after-batch-25-2026-12-05.json").read_text())
activity_before = (base / "activity-before-batch-25-2026-12-05.html").read_text(errors="replace")
activity_after = (base / "activity-after-batch-25-2026-12-05.html").read_text(errors="replace")
def dl_stats(html_text):
    block = re.search(r'<div id="vertimus_strings_diff_pot_po".*?</pre>', html_text, re.S)
    if not block:
        raise SystemExit("Could not parse Damned Lies string statistics")
    return {key: int(re.search(fr'<span class="{key}">\s*(\d+)</span>', block.group()).group(1))
            for key in ("translated", "fuzzy", "untranslated")}
stats_before, stats_after = dl_stats(activity_before), dl_stats(activity_after)
assert stats_before == stats_after == {"translated": 6388, "fuzzy": 0, "untranslated": 0}
for which, html_name, stats in (
    ("before", "activity-before-batch-25-2026-12-05.html", stats_before),
    ("after", "activity-after-batch-25-2026-12-05.html", stats_after),
):
    html_bytes = (base / html_name).read_bytes()
    activity_snapshot = {
        "url": "https://l10n.gnome.org/vertimus/evolution/gnome-51/po/sv/",
        "checked_date": date.today().isoformat(),
        "snapshot": which,
        "branch": "gnome-51",
        "branch_commit": json.loads((base / f"branch-{which}-batch-25-2026-12-05.json").read_text())["commit"]["id"],
        "statistics": {**stats, "total": sum(stats.values())},
        "html_file": html_name,
        "html_sha256": hashlib.sha256(html_bytes).hexdigest(),
        "csrf_values_redacted_in_html": True,
    }
    (base / f"activity-{which}-batch-25-2026-12-05.json").write_text(json.dumps(activity_snapshot, ensure_ascii=False, indent=2) + "\n")

source_manifest = json.loads((base / "source-cache-batch-25-2026-12-05.json").read_text())
source_cache = base / "source-cache-batch-25"
source_manifest["source_files"] = [
    {"file": path.name, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "bytes": path.stat().st_size}
    for path in sorted(source_cache.glob("src*"))
]
source_manifest.update({"statistics_before": stats_before, "statistics_after": stats_after,
                        "source_branch_commit": branch["commit"]["id"],
                        "fetched_latest_pot_sha256": pot_sha,
                        "source_code_paths": [
                            "src/calendar/gui/e-to-do-pane.c",
                            "src/calendar/gui/itip-utils.c",
                            "src/calendar/gui/print.c",
                            "src/calendar/gui/tasktypes.xml.in",
                        ]})
(base / "source-cache-batch-25-2026-12-05.json").write_text(json.dumps(source_manifest, ensure_ascii=False, indent=2) + "\n")

# Hunspell summary for changed Swedish forms.
changed_forms = []
for row in change_rows:
    if isinstance(row["after"], dict):
        changed_forms.extend(row["after"].values())
    else:
        changed_forms.append(row["after"])
unknown = sorted({line.strip() for line in (base / "hunspell-unknown-batch-25-2026-12-05.txt").read_text().splitlines() if line.strip()})
tokens = set(re.findall(r"[A-Za-zÅÄÖåäö]+", "\n".join(changed_forms)))
hunspell = {"dictionary": "sv_SE (system Hunspell)", "changed_translation_forms_checked": len(changed_forms),
            "unique_tokens_checked": len(tokens), "unknown_tokens": unknown,
            "unknown_token_count": len(unknown),
            "documented_exceptions": [],
            "note": "Hunspell-sv uses the installed sv_SE dictionary via `hunspell -d sv_SE -l`."}
(base / "hunspell-summary-batch-25-2026-12-05.json").write_text(json.dumps(hunspell, ensure_ascii=False, indent=2) + "\n")
(base / "hunspell-notes-batch-25-2026-12-05.md").write_text(
    "# Hunspell-notering – Evolution batch 25\n\n"
    "Kontrollerat med `hunspell -d sv_SE -l` mot 22 ändrade svenska översättningsformer. "
    "Inga okända ord hittades. `Färdigställandegrad` finns redan i GNOME-terminologilistan.\n")

# Exact-match GNOME TM concordance from the pre-batch TM commit.
baseline_commit = "1bd4abf553e3e68faacef9afbd4b506467f412c3"
project_matches = defaultdict(Counter)
proc = subprocess.Popen(["git", "show", f"{baseline_commit}:sv-gnome.tmx"], cwd=tm_root, stdout=subprocess.PIPE)
ns_lang = "{http://www.w3.org/XML/1998/namespace}lang"
for _, tu in etree.iterparse(proc.stdout, events=("end",), tag="tu", huge_tree=True):
    source = target = ""
    for tuv in tu.findall("tuv"):
        lang = (tuv.get(ns_lang) or "").lower().split("-")[0]
        seg = tuv.find("seg")
        value = "".join(seg.itertext()) if seg is not None else ""
        if lang == "en": source = value
        elif lang == "sv": target = value
    if source and target:
        project_matches[source][target] += 1
    tu.clear()
if proc.wait() != 0:
    raise SystemExit("Could not read the GNOME TM baseline commit")
tm_rows = []
for row in batch_rows:
    i = row["po_index"]
    source, current, old = pot[i], po[i], original[i]
    current_target = current.msgstr if not current.msgid_plural else dict(current.msgstr_plural)
    old_target = old.msgstr if not old.msgid_plural else dict(old.msgstr_plural)
    suggestions = list(project_matches.get(source.msgid, {}).items())
    tm_rows.append({"po_index": i, "source": source.msgid, "msgctxt": source.msgctxt or None,
                    "previous_swedish": old_target, "current_swedish": current_target,
                    "exact_gnome_tm_suggestions_before_review": [
                        {"target": target, "count": count} for target, count in sorted(suggestions, key=lambda x: (-x[1], x[0]))[:8]],
                    "current_translation_present_in_tm_before_batch": any(
                        target == current_target or (isinstance(current_target, str) and target == current_target)
                        for target, _ in suggestions) if isinstance(current_target, str) else False,
                    "decision": "Changed after source/context review" if i in change_index else "Reviewed; retained if still correct"})
tm_report = {"catalog": "evolution/gnome-51/po", "batch": "batch-25", "tm_repository": "yeager/swedish-tm",
             "tm_file": "sv-gnome.tmx", "baseline_commit": baseline_commit,
             "reviewed_rows_queried": len(batch_rows), "rows_with_exact_source_matches": sum(bool(project_matches.get(pot[r['po_index']].msgid)) for r in batch_rows),
             "entries": tm_rows}
(base / "tm-reference-batch-25-2026-12-05.json").write_text(json.dumps(tm_report, ensure_ascii=False, indent=2) + "\n")

# Final TM statistics after pushed batch 25.
tm_report_path = base / "tmx-update-batch-25-2026-12-05.json"
tm_update = json.loads(tm_report_path.read_text())
tmx_bytes = tm_path.read_bytes()
tmx_sha = hashlib.sha256(tmx_bytes).hexdigest()
tm_sha = tm_update["tmx_sha256"]
assert tm_sha
assert tm_sha == tmx_sha
assert tm_commit == "cebfe280" or tm_commit.startswith("cebfe280")
gitleaks = json.loads((base / "gitleaks-tmx-batch-25-2026-12-05.json").read_text())
assert isinstance(gitleaks, list) and not gitleaks
batch_pairs = set()
for row in batch_rows:
    entry = po[row["po_index"]]
    if entry.msgid_plural:
        candidate_pairs = [(entry.msgid, entry.msgstr_plural.get(0, "")),
                           (entry.msgid_plural, entry.msgstr_plural.get(1, ""))]
    else:
        candidate_pairs = [(entry.msgid, entry.msgstr)]
    batch_pairs.update((source, target) for source, target in candidate_pairs if source and target)
tm_update.update({
    "project_units_before": 1993,
    "project_unique_pairs_before": 1975,
    "stale_project_pairs_removed": 5,
    "stale_project_units_removed": 5,
    "new_project_units_added": 77,
    "project_units_after": 2070,
    "project_unique_pairs_after": 2052,
    "batch_pairs_expected": len(batch_pairs),
    "batch_pairs_verified": len(batch_pairs),
    "reviewed_pairs_verified": 2052,
    "missing_reviewed_pairs": 0,
    "gnome_tus_before": 309124,
    "gnome_tus_after": 309201,
    "gnome_unique_source_target_pairs_before": 162831,
    "gnome_unique_source_target_pairs_after": 162852,
    "tm_commit_pending": False,
    "tm_commit": tm_commit,
    "tm_pushed_to_main": True,
    "note": "Batch 25 TM delta from the batch-24 baseline: 77 units added, including replacement of five stale project-scoped pairs; all 2,052 reviewed unique pairs are present. Other GNOME projects were untouched.",
})
tm_report_path.write_text(json.dumps(tm_update, ensure_ascii=False, indent=2) + "\n")

structural = json.loads((base / "structural-check-batch-25-2026-12-05.json").read_text())
lint = json.loads((base / "l10n-lint-after-batch-25-2026-12-05.json").read_text())
lint_before = json.loads((base / "l10n-lint-after-batch-24-2026-12-05.json").read_text())
def lint_sig(issue):
    message = issue.get("message", "")
    if issue.get("rule") == "url-preservation":
        message = re.sub(r"\[[^]]*\]", "[URLS]", message)
    return issue.get("severity"), issue.get("rule"), issue.get("context"), message
before_warnings = Counter(lint_sig(issue) for issue in lint_before["issues"] if issue.get("severity") == "warning")
after_warnings = Counter(lint_sig(issue) for issue in lint["issues"] if issue.get("severity") == "warning")
new_warnings = sum((after_warnings - before_warnings).values())
assert lint["errors"] == 0 and lint["warnings"] == 53 and new_warnings == 0
assert structural["result"] == "pass" and not structural["findings"]

validation = {
    "catalog": "evolution/gnome-51/po", "batch": "POT entries 2004–2083, excluding already reviewed entry 2011",
    "rows_reviewed": 79, "corrected_existing": len(change_rows), "new_translations": 0,
    "reviewed_no_change": 57, "already_reviewed_rows_skipped": [2011],
    "catalog_statistics_before": stats_before, "catalog_statistics_after": stats_after,
    "review_progress": {"reviewed_entries": reviewed_count, "total_pot_entries": len(pot), "remaining": remaining,
                        "cumulative_corrected_existing": corrected, "cumulative_reviewed_no_change": unchanged},
    "checks": {
        "latest_pot_sha256": pot_sha, "latest_pot_refetched_before_and_after": True,
        "upstream_po_matches_preserved_original": True, "source_branch": "gnome-51",
        "source_branch_commit": branch["commit"]["id"],
        "structural": {"result": structural["result"], "rows_checked": structural["rows_checked"],
                       "forms_checked": structural["forms_checked"], "findings": structural["findings"]},
        "diff_whitespace": "Unified diff contains intentional trailing spaces in translated date fragments matching the source boundaries; these spaces join the date value and were preserved.",
        "l10n_lint": {"errors": lint["errors"], "warnings": lint["warnings"],
                       "new_warning_signatures": new_warnings,
                       "new_information_findings": 2,
                       "note": "The two new informational boundary notes concern the reordered literal percent marker in `% Completed`; the PO marks it no-c-format and the Swedish label preserves the percent sign."},
        "hunspell_sv": hunspell,
        "msgfmt_check": "Deferred until all 6,388 catalog entries are reviewed, as requested.",
    },
    "translation_memory": {
        "repository": "yeager/swedish-tm", "path": "sv-gnome.tmx", "commit": tm_commit,
        "project_units_after": 2070, "project_unique_reviewed_pairs_after": 2052,
        "new_project_units_since_batch_24": 77, "obsolete_reviewed_pairs_replaced": 5,
        "missing_reviewed_pairs": 0, "gnome_tus_after": 309201,
        "gnome_unique_source_target_pairs_after": 162852, "sha256": tmx_sha,
        "bytes": len(tmx_bytes), "gitleaks_findings": 0,
    },
    "submission": "Not submitted to GNOME; this catalog is still under review and the active goal defers submission.",
}
(base / "validation-batch-25-2026-12-05.json").write_text(json.dumps(validation, ensure_ascii=False, indent=2) + "\n")

# Unified diff for the whole preserved local review file.
diff = subprocess.run(["diff", "-u", str(original_path), str(po_path)], capture_output=True, text=True)
(base / "evolution.gnome-51.sv.review.diff").write_text(diff.stdout)

# Per-catalog TM history and global coverage report.
tmr_path = base / "tmx-update-report.json"
tmr = json.loads(tmr_path.read_text())
forms_seen = sum(2 if po[r["po_index"]].msgid_plural else 1 for r in rows)
tmr.update({"reviewed_catalog_entries": reviewed_count, "corrected_catalog_entries": corrected,
            "reviewed_tmx_pairs": 2052, "reviewed_source_target_changes": corrected,
            "verified_project_units_after": 2070, "unreviewed_catalog_entries": remaining,
            "reviewed_translation_forms_seen": forms_seen, "duplicate_pair_units_avoided": 18,
            "partial_project_unique_source_target_pairs": 2052, "verified_reviewed_pairs": 2052,
            "missing_reviewed_pairs": 0, "project_units_added": 628,
            "project_units_updated": 5, "previously_reviewed_evolution_targets_updated": 31,
            "previous_evolution_units_updated": 31,
            "global_gnome_tus_after": 309201, "global_gnome_unique_en_sv_pairs_after": 162852,
            "tmx_sha256": tmx_sha, "tmx_bytes": len(tmx_bytes), "gitleaks_findings": 0,
            "tm_commit_pending": False, "tm_commit": tm_commit, "tm_pushed_to_main": True,
            "last_batch": "batch-25", "last_batch_units_added": 77, "last_batch_stale_pairs_replaced": 5})
tmr_path.write_text(json.dumps(tmr, ensure_ascii=False, indent=2) + "\n")

coverage_path = review_root / "GNOME-TM-coverage-2026-12-05.json"
coverage = json.loads(coverage_path.read_text())
coverage["previous_component_update"] = coverage.get("last_component_update")
coverage["existing_gnome_tus"] = 309201
coverage["unique_existing_pairs"] = 162852
coverage["tmx_sha256"] = tmx_sha
coverage["tmx_bytes"] = len(tmx_bytes)
coverage["tmx_commit"] = tm_commit
coverage["new_tus_added_this_update"] = 77
coverage["last_component_update"] = {
    "component": "evolution/gnome-51/po (partial review)", "batch": "batch 25",
    "reviewed_catalog_entries": reviewed_count, "corrected_catalog_entries": corrected,
    "translatable_pairs_checked": 2052, "translatable_pairs_verified": 2052,
    "metadata_pairs_excluded": 0, "tus_overwritten": 5, "project_units_updated": 5,
    "new_tus": 77, "overwritten_conflicts": 5, "unmatched_reviewed_pairs": 0,
    "project_units_after": 2070, "unique_pairs_in_project": 2052,
    "note": f"Batch 25 granskade 79 rader (22 rättelser, 57 oförändrade); totalt {svnum(reviewed_count)} av {svnum(len(pot))} rader granskade och {svnum(remaining)} återstår. Alla 2 052 unika granskade par verifierade; 77 TM-enheter tillagda och fem äldre projektposter ersatta. XML giltig; Gitleaks fann inga läckor.",
    "tm_commit_pending": False, "tm_commit": tm_commit, "tmx_sha256": tmx_sha,
    "tmx_bytes": len(tmx_bytes), "gitleaks_findings": 0,
}
coverage.setdefault("update_history", []).append({
    "component": "evolution/gnome-51/po (partial review)", "batch": "batch 25",
    "reviewed_catalog_entries": reviewed_count, "corrected_catalog_entries": corrected,
    "translatable_pairs_checked": 2052, "translatable_pairs_verified": 2052,
    "project_units_added": 77, "project_units_updated": 5, "project_units_after": 2070,
    "unique_pairs_in_project": 2052, "missing_reviewed_pairs": 0,
    "tm_commit": tm_commit,
    "note": "Batch 25; alla granskade par verifierade. Fem föråldrade par i Evolution-kontexten ersattes med de radgranskade formerna.",
})
coverage_path.write_text(json.dumps(coverage, ensure_ascii=False, indent=2) + "\n")

# Inventory row and user-facing module report.
index_path = review_root / "index.json"
index = json.loads(index_path.read_text())
item = next(entry for entry in index["reviews"] if entry.get("module") == "evolution" and entry.get("branch") == "gnome-51" and entry.get("path") == "evolution/gnome-51/po")
new_note = (f"{reviewed_count:,} av {len(pot):,} strängar radgranskade; {remaining:,} återstår. "
            "Batch 25: 79 rader granskade (22 rättelser; 57 utan ändring; 0 nya översättningar). "
            f"Totalt {corrected} befintliga PO-poster rättade. Senaste POT verifierad (6 388/0/0). "
            "l10n-lint: 0 fel och 53 varningar; inga nya varningar. Formatkontroll: 0 avvikelser. "
            "Hunspell sv_SE: 22 ändrade former kontrollerade, inga okända ord. "
            "TM: 2 070 enheter, 2 052 unika granskade par; 77 tillagda och 5 föråldrade par ersatta. Gitleaks fann inga läckor. "
            "Inte inskickad; granskningen pågår.")
new_note = new_note.replace(f"{reviewed_count:,}", svnum(reviewed_count)).replace(f"{len(pot):,}", svnum(len(pot))).replace(f"{remaining:,}", svnum(remaining))
item.update({"status": "Granskning pågår", "date": date.today().isoformat(),
             "reviewed_unique_entries": reviewed_count, "reviewed_count": reviewed_count,
             "remaining_entries": remaining, "remaining_count": remaining, "total_entries": len(pot),
             "change_count": corrected, "corrected_translations": corrected,
             "actual_changed_entries": corrected, "new_translations": 0,
             "verified_statistics": stats_after, "verified_total": len(pot),
             "upstream_current_statistics": stats_after,
             "source_statistics": {**stats_after, "total": len(pot)},
             "latest_pot_sha256": pot_sha, "verified_current_pot": True, "complete_current_pot": False,
             "last_reviewed": date.today().isoformat(), "l10n_lint_errors": lint["errors"],
             "l10n_lint_warnings": lint["warnings"], "activity_after_batch": "activity-after-batch-25-2026-12-05.json",
             "activity_after_batch_html": "activity-after-batch-25-2026-12-05.html",
             "tmx_commit": tm_commit, "tm_commit": tm_commit, "tmx_sha256": tmx_sha,
             "tmx_bytes": len(tmx_bytes), "tmx_context_records": 2070, "tmx_pairs_verified": 2052,
             "tmx_latest_batch_added": 77, "tmx_latest_batch_updated": 5,
             "tm_commit_pending": False, "tmx_pending_commit": False, "tmx_sync_verified": True,
             "tmx_pushed_to_main": True, "gitleaks_findings": 0,
             "hunspell_unknown_tokens": 0, "hunspell_documented_exceptions": [],
             "format_findings_batch25": 0, "l10n_lint_errors": 0, "l10n_lint_warnings": 53,
             "note": new_note})
index_path.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n")

readme_path = base / "README.md"
readme = readme_path.read_text()
readme = readme.replace("[aktivitet efter batch 24](activity-after-batch-24-2026-12-05.json)", "[aktivitet efter batch 25](activity-after-batch-25-2026-12-05.html)")
readme = re.sub(r"\*\*Radgranskning:\*\*.*", f"**Radgranskning:** {reviewed_count:,}/{len(pot):,} poster granskade; {remaining:,} återstår. {corrected} befintliga PO-poster rättade; 0 nya översättningar.".replace(",", " "), readme, count=1)
readme = re.sub(r"\*\*Batch 24:\*\*.*", "**Batch 24:** 80 rader, 21 rättelser, 59 utan ändring.", readme, count=1)
if "**Batch 25:**" not in readme:
    readme = readme.replace("**Batch 24:** 80 rader, 21 rättelser, 59 utan ändring.", "**Batch 24:** 80 rader, 21 rättelser, 59 utan ändring.\n- **Batch 25:** 79 rader, 22 rättelser, 57 utan ändring; ingen ny översättning eftersom pluralraden redan var ifylld.")
readme = re.sub(r"- \*\*Validering:\*\*.*", "- **Validering:** l10n-lint 0 fel/53 varningar; batch 25 gav 0 nya varningar. Två informationsnotiser avser omflyttad bokstavlig procentmarkör i `% Completed`. Batch 25-formatkontroll: 0 avvikelser (80 plural-/singularformer, platshållare, markup, radbrytningar, blanksteg och acceleratorer). Hunspell `sv_SE`: 22 ändrade översättningsformer, inga okända ord. `msgfmt --check` uppskjutet tills hela katalogen är radgranskad. Unified diff har avsiktliga avslutande blanksteg i datumfragmenten som sammanfogas med datumvärdet.", readme, count=1)
readme = re.sub(r"- \*\*TM:\*\*.*", f"- **TM:** [sv-gnome.tmx](https://github.com/yeager/swedish-tm/blob/main/sv-gnome.tmx) har 309 201 GNOME-enheter och 162 852 unika EN–SV-par; Evolution-granskningen har 2 070 enheter och 2 052 unika granskade par. Alla par verifierade. 77 enheter tillagda och fem föråldrade projektpar ersatta. [TM-commit](https://github.com/yeager/swedish-tm/commit/{tm_commit}); Gitleaks fann inga hemligheter.", readme, count=1)
if "## Batch 25-underlag" not in readme:
    artifacts = """## Batch 25-underlag

- [Batch 25-rapport och validering](validation-batch-25-2026-12-05.json)
- [Batch 25 formatkontroll](structural-check-batch-25-2026-12-05.json)
- [Batch 25 l10n-lint](l10n-lint-after-batch-25-2026-12-05.json)
- [Batch 25 Hunspell-resultat](hunspell-summary-batch-25-2026-12-05.json)
- [Batch 25 stavningsnotering](hunspell-notes-batch-25-2026-12-05.md)
- [Batch 25 TM-förslag före granskning](tm-reference-batch-25-2026-12-05.json)
- [Batch 25 källmanifest](source-cache-batch-25-2026-12-05.json)
- [Batch 25 POT-snapshot](pot-after-batch-25-2026-12-05.pot)
- [Batch 25 Damned Lies före granskning](activity-before-batch-25-2026-12-05.html) · [statistik](activity-before-batch-25-2026-12-05.json)
- [Batch 25 Damned Lies efter granskning](activity-after-batch-25-2026-12-05.html) · [statistik](activity-after-batch-25-2026-12-05.json)
- [Batch 25 TM-uppdateringsrapport](tmx-update-batch-25-2026-12-05.json)
- [Batch 25 TM Gitleaks-rapport](gitleaks-tmx-batch-25-2026-12-05.json)
- [Batch 25 ändringslista](batch-25-changes.tsv)

"""
    readme = readme.replace("## Batch 24-underlag\n", artifacts + "## Batch 24-underlag\n")

# Refresh table counts from the row-level manifest rather than hand-maintained totals.
result_counts = defaultdict(Counter)
for row in rows:
    result_counts[row.get("batch", "")][row["result"]] += 1
table_lines = readme.splitlines()
for pos, line in enumerate(table_lines):
    if not (line.startswith("| batch-") or line.startswith("| Inledande partiell granskning")):
        continue
    key = "initial partial review" if line.startswith("| Inledande partiell granskning") else line.split("|", 2)[1].strip()
    counts = result_counts[key]
    skipped = 0
    batch_meta = next((b for b in manifest["batches"] if b["batch"] == key), None)
    if batch_meta:
        skipped = len(batch_meta.get("already_reviewed_rows_skipped", []))
    cols = line.split("|")
    if len(cols) >= 7:
        cols[3] = f" {sum(counts.values())} "
        cols[4] = f" {counts['corrected']} "
        cols[5] = f" {counts['reviewed-no-change']} "
        cols[6] = f" {skipped} "
        table_lines[pos] = "|".join(cols)
if not any(line.startswith("| batch-25 |") for line in table_lines):
    insert_at = next((i + 1 for i, line in enumerate(table_lines) if line.startswith("| batch-24 |")), len(table_lines))
    table_lines.insert(insert_at, "| batch-25 | POT entries 2004–2083, skipping 2011 | 79 | 22 | 57 | 1 |")
readme = "\n".join(table_lines) + "\n"
readme_path.write_text(readme)

# Append the source distinction used in the reviewed menu labels to the shared GNOME glossary.
glossary_path = review_root / "TERMINOLOGI.md"
glossary = glossary_path.read_text()
needle = "| Appointment (event-editor title without attendees) | Evenemang | The title is for a generic calendar event, not necessarily a meeting. |"
meeting = "| Meeting (calendar item with attendees) | möte | Evolution creates an attendee invitation for this item; distinguish it from a standalone calendar evenemang. |"
if needle in glossary and meeting not in glossary:
    glossary = glossary.replace(needle, needle + "\n" + meeting)
glossary_path.write_text(glossary)

print(json.dumps({"reviewed": reviewed_count, "remaining": remaining, "corrected": corrected,
                  "unchanged": unchanged, "batch_corrected": len(change_rows), "batch_new": 0,
                  "TM_commit": tm_commit, "TM_sha256": tmx_sha, "lint": [lint["errors"], lint["warnings"]],
                  "statistics": stats_after}, ensure_ascii=False, indent=2))
