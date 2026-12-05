import hashlib
import html
import json
import re
import subprocess
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

from lxml import etree
import polib

base = Path(__file__).parent
tm_root = Path("/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm")
tmx = tm_root / "sv-gnome.tmx"
po = polib.pofile(str(base / "evolution.gnome-51.sv.reviewed.po"))
pot = polib.pofile(str(base / "pot-before-batch-26-2026-12-05.pot"))
manifest = json.loads((base / "row-review-progress.json").read_text())
batch_rows = [r for r in manifest["reviewed_keys"] if r.get("batch") == "batch-26"]
project = "gnome:reviewed/evolution/gnome-51/po/partial-2026-12-05"
context = "GNOME catalog: evolution/gnome-51/po; row-reviewed Swedish strings"
xml_lang = "{http://www.w3.org/XML/1998/namespace}lang"
baseline_commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=tm_root, text=True).strip()


def get_prop(node, name):
    return next((el.text or "" for el in node.findall("prop") if el.get("type") == name), "")


def get_segment(node, language):
    for tuv in node.findall("tuv"):
        if (tuv.get(xml_lang) or "").lower().split("-")[0] == language:
            segment = tuv.find("seg")
            return "".join(segment.itertext()) if segment is not None else ""
    return ""


def entry_pairs(entry):
    if not entry.msgid_plural:
        return [(entry.msgid, entry.msgstr)]
    return [(entry.msgid, entry.msgstr_plural.get(0, "")),
            (entry.msgid_plural, entry.msgstr_plural.get(1, ""))]


# Query the exact pre-batch TM to expose suggestions and avoid accepting them blindly.
proc = subprocess.Popen(["git", "show", f"{baseline_commit}:sv-gnome.tmx"], cwd=tm_root, stdout=subprocess.PIPE)
matches = defaultdict(Counter)
for _, tu in etree.iterparse(proc.stdout, events=("end",), tag="tu", huge_tree=True):
    prop = get_prop(tu, "project")
    if prop.startswith("gnome:"):
        source, target = get_segment(tu, "en"), get_segment(tu, "sv")
        if source and target:
            matches[source][target] += 1
    tu.clear()
    while tu.getprevious() is not None:
        del tu.getparent()[0]
if proc.wait() != 0:
    raise SystemExit("Could not read the GNOME TM baseline commit")

tm_entries = []
for row in batch_rows:
    i = row["po_index"]
    entry, source = po[i], pot[i]
    current = entry.msgstr if not entry.msgid_plural else dict(entry.msgstr_plural)
    suggestions = list(matches.get(source.msgid, {}).items())
    tm_entries.append({
        "po_index": i,
        "source": source.msgid,
        "msgctxt": source.msgctxt or None,
        "current_swedish": current,
        "exact_gnome_tm_suggestions_before_review": [
            {"target": target, "count": count}
            for target, count in sorted(suggestions, key=lambda x: (-x[1], x[0]))[:8]
        ],
        "decision": "Changed after source/context review" if row["result"] == "corrected" else "Reviewed independently; retained when accurate",
    })
(base / "tm-reference-batch-26-2026-12-05.json").write_text(json.dumps({
    "catalog": "evolution/gnome-51/po", "batch": "batch-26", "tm_repository": "yeager/swedish-tm",
    "tm_file": "sv-gnome.tmx", "baseline_commit": baseline_commit, "reviewed_rows_queried": len(batch_rows),
    "rows_with_exact_source_matches": sum(bool(matches.get(pot[r["po_index"]].msgid)) for r in batch_rows),
    "entries": tm_entries,
}, ensure_ascii=False, indent=2) + "\n")

expected = set()
reviewed_source_ids = set()
contexts = defaultdict(set)
for row in manifest["reviewed_keys"]:
    entry = po[row["po_index"]]
    for source, target in entry_pairs(entry):
        if source:
            reviewed_source_ids.add(source)
        if source and target:
            expected.add((source, target))
            contexts[(source, target)].add(entry.msgctxt or "")

raw_before = tmx.read_bytes()
tu_re = re.compile(rb"<tu\b[^>]*>.*?</tu>", re.S)
project_before = []
global_tus_before = 0
global_pairs_before = set()
for match in tu_re.finditer(raw_before):
    node = etree.fromstring(match.group(0))
    prop = get_prop(node, "project")
    pair = (get_segment(node, "en"), get_segment(node, "sv"))
    if prop == project:
        project_before.append((pair, match.group(0)))
    if prop.startswith("gnome:"):
        global_tus_before += 1
        global_pairs_before.add(pair)

stale_pairs = {pair for pair, _ in project_before if pair[0] in reviewed_source_ids and pair not in expected}
raw_without_stale = tu_re.sub(
    lambda match: b"" if get_prop(etree.fromstring(match.group(0)), "project") == project
    and (get_segment(etree.fromstring(match.group(0)), "en"), get_segment(etree.fromstring(match.group(0)), "sv")) in stale_pairs
    else match.group(0), raw_before)
kept_pairs = {pair for pair, _ in project_before if pair not in stale_pairs}
missing = expected - kept_pairs
msgctxt_by_pair = defaultdict(set)
for row in manifest["reviewed_keys"]:
    entry = po[row["po_index"]]
    for pair in entry_pairs(entry):
        if pair[0] and pair[1]:
            msgctxt_by_pair[pair].add(entry.msgctxt or "")

units = []
for source, target in sorted(missing):
    cts = sorted(msgctxt_by_pair[(source, target)])
    ctxt = cts[0] if len(cts) == 1 and cts[0] else ""
    unit = ["    <tu>", f"      <prop type=\"project\">{html.escape(project)}</prop>",
            f"      <prop type=\"context\">{html.escape(context)}</prop>"]
    if ctxt:
        unit.append(f"      <prop type=\"msgctxt\">{html.escape(ctxt)}</prop>")
    unit += [f"      <tuv xml:lang=\"en\"><seg>{html.escape(source)}</seg></tuv>",
             f"      <tuv xml:lang=\"sv\"><seg>{html.escape(target)}</seg></tuv>", "    </tu>"]
    units.append("\n".join(unit).encode("utf-8"))

if b"  </body>" not in raw_without_stale:
    raise SystemExit("TMX closing body tag not found")
raw_after = raw_without_stale.replace(b"  </body>", b"\n" + b"\n".join(units) + b"\n  </body>", 1)
creation_date = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
raw_after = re.sub(rb'(creationdate=")[0-9]{8}T[0-9]{6}Z(")',
                   lambda m: m.group(1) + creation_date.encode("ascii") + m.group(2), raw_after, count=1)
tmx.write_bytes(raw_after)

root = etree.parse(str(tmx), etree.XMLParser(huge_tree=True)).getroot()
project_units_after = 0
project_pairs_after = set()
global_tus_after = 0
global_pairs_after = set()
for node in root.findall(".//tu"):
    prop = get_prop(node, "project")
    pair = (get_segment(node, "en"), get_segment(node, "sv"))
    if prop == project:
        project_units_after += 1
        project_pairs_after.add(pair)
    if prop.startswith("gnome:"):
        global_tus_after += 1
        global_pairs_after.add(pair)
missing_after = expected - project_pairs_after
if missing_after:
    raise SystemExit(f"{len(missing_after)} reviewed source/target pairs missing after TMX update")

report = {
    "catalog": "evolution/gnome-51/po partial review", "batch": "batch-26",
    "reviewed_po_rows": len(batch_rows), "cumulative_reviewed_rows": len(manifest["reviewed_keys"]),
    "expected_current_reviewed_unique_pairs": len(expected),
    "project_units_before": len(project_before), "project_unique_pairs_before": len({p for p, _ in project_before}),
    "stale_project_pairs_removed": len(stale_pairs), "new_project_units_added": len(units),
    "project_units_after": project_units_after, "project_unique_pairs_after": len(project_pairs_after),
    "batch_pairs_verified": len(expected), "missing_reviewed_pairs": len(missing_after),
    "gnome_tus_before": global_tus_before, "gnome_tus_after": global_tus_after,
    "gnome_unique_source_target_pairs_after": len(global_pairs_after),
    "tmx_sha256": hashlib.sha256(raw_after).hexdigest(), "tmx_bytes": len(raw_after),
    "creationdate_utc": creation_date, "xml_well_formed": True, "tm_commit_pending": True,
    "note": "Batch 26 reviewed strings synchronized in the Evolution gnome-51 project scope; stale pairs are replaced only for reviewed source strings.",
}
(base / "tmx-update-batch-26-2026-12-05.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
print(json.dumps(report, ensure_ascii=False, indent=2))
