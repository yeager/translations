import hashlib
import html
import json
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

from lxml import etree
import polib

base = Path(__file__).parent
tmx = Path("/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-gnome.tmx")
po = polib.pofile(str(base / "evolution.gnome-51.sv.reviewed.po"))
manifest = json.loads((base / "row-review-progress.json").read_text())
rows = manifest["reviewed_keys"]
project = "gnome:reviewed/evolution/gnome-51/po/partial-2026-12-05"
context = "GNOME catalog: evolution/gnome-51/po; row-reviewed Swedish strings"
xml_lang = "{http://www.w3.org/XML/1998/namespace}lang"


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


reviewed_source_ids = set()
expected = set()
for row in rows:
    entry = po[row["po_index"]]
    for source, target in entry_pairs(entry):
        if source:
            reviewed_source_ids.add(source)
        if source and target:
            expected.add((source, target))

raw_before = tmx.read_bytes()
tu_re = re.compile(rb"<tu\b[^>]*>.*?</tu>", re.S)
project_before = []
global_tus_before = 0
global_pairs_before = set()
for match in tu_re.finditer(raw_before):
    node = etree.fromstring(match.group(0))
    prop = get_prop(node, "project")
    source, target = get_segment(node, "en"), get_segment(node, "sv")
    if prop == project:
        project_before.append(((source, target), match.group(0)))
    if prop.startswith("gnome:"):
        global_tus_before += 1
        global_pairs_before.add((source, target))

stale_pairs = {pair for pair, _ in project_before
               if pair[0] in reviewed_source_ids and pair not in expected}
removed_tus = 0
parts = []
for match in tu_re.finditer(raw_before):
    fragment = match.group(0)
    node = etree.fromstring(fragment)
    pair = (get_segment(node, "en"), get_segment(node, "sv"))
    if get_prop(node, "project") == project and pair in stale_pairs:
        removed_tus += 1
        continue
    parts.append(fragment)

def keep_or_remove_tu(match):
    node = etree.fromstring(match.group(0))
    pair = (get_segment(node, "en"), get_segment(node, "sv"))
    if get_prop(node, "project") == project and pair in stale_pairs:
        return b""
    return match.group(0)


base_without_stale = tu_re.sub(keep_or_remove_tu, raw_before)
kept_project_pairs = {pair for pair, _ in project_before if pair not in stale_pairs}
missing = expected - kept_project_pairs
msgctxt_by_pair = defaultdict(set)
for row in rows:
    entry = po[row["po_index"]]
    for pair in entry_pairs(entry):
        if pair[0] and pair[1]:
            msgctxt_by_pair[pair].add(entry.msgctxt or "")

units = []
for source, target in sorted(missing):
    contexts = sorted(msgctxt_by_pair[(source, target)])
    ctxt = contexts[0] if len(contexts) == 1 and contexts[0] else ""
    unit = ["    <tu>",
            f"      <prop type=\"project\">{html.escape(project)}</prop>",
            f"      <prop type=\"context\">{html.escape(context)}</prop>"]
    if ctxt:
        unit.append(f"      <prop type=\"msgctxt\">{html.escape(ctxt)}</prop>")
    unit += [f"      <tuv xml:lang=\"en\"><seg>{html.escape(source)}</seg></tuv>",
             f"      <tuv xml:lang=\"sv\"><seg>{html.escape(target)}</seg></tuv>",
             "    </tu>"]
    units.append("\n".join(unit).encode("utf-8"))

if b"  </body>" not in base_without_stale:
    raise SystemExit("TMX closing body tag not found")
raw_after = base_without_stale.replace(b"  </body>", b"\n" + b"\n".join(units) + b"\n  </body>", 1)
creation_date = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
raw_after = re.sub(rb'(creationdate=")[0-9]{8}T[0-9]{6}Z(")',
                   lambda match: match.group(1) + creation_date.encode("ascii") + match.group(2),
                   raw_after, count=1)
tmx.write_bytes(raw_after)

tree = etree.parse(str(tmx), etree.XMLParser(huge_tree=True))
project_after = 0
project_pairs_after = set()
global_tus_after = 0
global_pairs_after = set()
for node in tree.getroot().findall(".//tu"):
    prop = get_prop(node, "project")
    pair = (get_segment(node, "en"), get_segment(node, "sv"))
    if prop == project:
        project_after += 1
        project_pairs_after.add(pair)
    if prop.startswith("gnome:"):
        global_tus_after += 1
        global_pairs_after.add(pair)
missing_after = expected - project_pairs_after
if missing_after:
    raise SystemExit(f"{len(missing_after)} reviewed source/target pairs missing after TMX update")

report = {
    "catalog": "evolution/gnome-51/po partial review",
    "batch": "batch-25",
    "reviewed_po_rows": sum(row.get("batch") == "batch-25" for row in rows),
    "cumulative_reviewed_rows": len(rows),
    "expected_current_reviewed_unique_pairs": len(expected),
    "project_units_before": len(project_before),
    "project_unique_pairs_before": len({pair for pair, _ in project_before}),
    "stale_project_pairs_removed": len(stale_pairs),
    "stale_project_units_removed": removed_tus,
    "new_project_units_added": len(units),
    "project_units_after": project_after,
    "project_unique_pairs_after": len(project_pairs_after),
    "batch_pairs_verified": len(expected),
    "missing_reviewed_pairs": len(missing_after),
    "gnome_tus_before": global_tus_before,
    "gnome_tus_after": global_tus_after,
    "gnome_unique_source_target_pairs_after": len(global_pairs_after),
    "tmx_sha256": hashlib.sha256(raw_after).hexdigest(),
    "tmx_bytes": len(raw_after),
    "creationdate_utc": creation_date,
    "xml_well_formed": True,
    "tm_commit_pending": True,
    "note": "The reviewed Evolution-51 rows are synchronized in the project-specific GNOME TM. Old project-scoped pairs for reviewed sources are replaced when absent from the current reviewed source/target set; other GNOME projects are untouched.",
}
(base / "tmx-update-batch-25-2026-12-05.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
print(json.dumps(report, ensure_ascii=False, indent=2))
