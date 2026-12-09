import json
import pathlib
import xml.etree.ElementTree as ET

import polib
import requests

D = pathlib.Path(__file__).parent
ROOT = D.parent.parent
HOME = pathlib.Path.home()
ENV = {
    line.split("=", 1)[0]: line.split("=", 1)[1].strip().strip("\"'")
    for line in (HOME / ".config/l10n/transifex.env").read_text().splitlines()
    if "=" in line and not line.startswith("#")
}
TOKEN = ENV["TRANSIFEX_TOKEN"]
BASE = "https://rest.api.transifex.com"
HEAD = {"Authorization": f"Bearer {TOKEN}", "Accept": "application/vnd.api+json"}
BULK = {
    **HEAD,
    "Content-Type": 'application/vnd.api+json;profile="bulk"',
}
MAIN = "o:linuxdeepin:p:deepin-device-manager:r:deepin-device-manager"
LEGACY = "o:linuxdeepin:p:deepin-device-manager:r:b97583e592a1a4cda05b276b6f193e45"
FIX = {
    535: "Etthundra",
    536: "Etthundratvå",
    537: "Etthundrafyra",
    538: "Etthundrasex",
    539: "Etthundraåtta",
    540: "Etthundratio",
    541: "Etthundratolv",
    542: "Etthundrafjorton",
    543: "Etthundrasexton",
    544: "Etthundraarton",
    545: "Etthundratjugo",
    546: "Etthundratjugotvå",
    547: "Etthundratjugofyra",
    548: "Etthundratjugosex",
    549: "Etthundratjugoåtta",
    550: "Etthundranittiotvå",
    551: "Tvåhundrafemtiosex",
    572: "Försök igen eller lämna återkoppling",
}


def get_all(url, params=None):
    rows = []
    while url:
        response = requests.get(url, headers=HEAD, params=params, timeout=40)
        response.raise_for_status()
        data = response.json()
        included = {item["id"]: item for item in data.get("included", [])}
        for item in data["data"]:
            item = dict(item)
            source_id = (
                item.get("relationships", {})
                .get("resource_string", {})
                .get("data", {})
                .get("id")
            )
            item["_source"] = included.get(source_id, {}).get("attributes", {})
            rows.append(item)
        url = data.get("links", {}).get("next")
        params = None
    return rows


def target(item):
    return (item.get("attributes", {}).get("strings") or {}).get("other")


local = json.loads((ROOT / "live.json").read_text())
selected = sorted(
    [
        row
        for row in local
        if row["resource"] == MAIN and 500 <= row["order"] < 600
    ],
    key=lambda row: row["order"],
)
if len(selected) != 100:
    raise SystemExit(f"Expected 100 rows, got {len(selected)}")

api = []
for resource_id in (MAIN, LEGACY):
    api.extend(
        get_all(
            BASE + "/resource_translations",
            {
                "filter[resource]": resource_id,
                "filter[language]": "l:sv",
                "include": "resource_string",
            },
        )
    )
by_id = {row["id"]: row for row in api}
original = {
    row["id"]: row
    for row in json.loads((ROOT / "live-batch-0500-0599.json").read_text())
}
uploads = json.loads((D / "upload-results.json").read_text())
original_legacy = json.loads((ROOT / "live-api-main-and-legacy.json").read_text())
for row in selected:
    current = by_id.get(row["id"])
    if current is None:
        raise SystemExit("Current Transifex row is missing: " + row["id"])
    source = current["_source"].get("strings", {}).get("other")
    if source != row["source"]:
        raise SystemExit(f"Source changed at order {row['order']}")
    row["target_before"] = original[row["id"]]["target_before"]
    row["target_after"] = FIX.get(row["order"], row["target_before"])
    if target(current) != row["target_after"]:
        raise SystemExit(f"Expected API readback differs at order {row['order']}")

changes = []
for row in selected:
    before = original[row["id"]]["target_before"]
    after = FIX.get(row["order"], before)
    if before != after:
        changes.append(
            {
                "id": row["id"],
                "resource": MAIN,
                "order": row["order"],
                "context": row.get("context") or "",
                "source": row["source"],
                "target_before": before,
                "target_after": after,
                "decision": "change",
                "reason": "Radgranskad i sammanhang. Svensk talordsstavning eller ordval rättat.",
            }
        )
for row in selected:
    after = FIX.get(row["order"])
    if after is None:
        continue
    for duplicate in original_legacy:
        if (
            duplicate["source"] == row["source"]
            and (duplicate.get("context") or "") == (row.get("context") or "")
            and duplicate["resource"] == LEGACY
            and duplicate["target"] != after
        ):
            changes.append(
                {
                    "id": duplicate["id"],
                    "resource": LEGACY,
                    "source": duplicate["source"],
                    "context": duplicate.get("context") or "",
                    "target_before": duplicate["target"],
                    "target_after": after,
                    "decision": "sync-reviewed-duplicate",
                    "reviewed_source_id": row["id"],
                    "reason": "Samma källa och kontext; återanvänder radgranskad översättning.",
                }
            )

if sum(change["resource"] == MAIN for change in changes) != len(FIX):
    raise SystemExit("Expected 18 current-resource corrections")

updated = []
for resource_id in (MAIN, LEGACY):
    updated.extend(
        get_all(
            BASE + "/resource_translations",
            {
                "filter[resource]": resource_id,
                "filter[language]": "l:sv",
                "include": "resource_string",
            },
        )
    )
updated_by_id = {row["id"]: row for row in updated}
readback = []
for row in selected:
    current = updated_by_id[row["id"]]
    attributes = current["attributes"]
    actual = target(current)
    if actual != row["target_after"]:
        raise SystemExit(f"Readback mismatch for {row['id']}: {actual!r}")
    order = row["order"]
    if order < 535:
        reason = "Talord kontrollerat; svensk sammansättning och stavning är korrekt."
    elif order <= 551:
        reason = "Talord radgranskat; hundratal och efterföljande tal skrivs ihop enligt ISOF."
    elif order <= 559:
        reason = "Maskinvaru-/grafikterm och versionsetikett kontrollerad i sitt sammanhang."
    elif order == 560:
        reason = "Kernel-fältet Uniq bevaras som teknisk identifierare."
    elif order == 561:
        reason = "MSC bevaras som teknisk förkortning."
    elif order == 572:
        reason = "Uppmaningen om återkoppling omformulerad till idiomatisk svenska."
    else:
        reason = "Maskinvarukategori eller statusfras kontrollerad i sitt UI-sammanhang."
    readback.append(
        {
            "id": row["id"],
            "resource": MAIN,
            "order": order,
            "context": row.get("context") or "",
            "source": row["source"],
            "target_before": row["target_before"],
            "target_after": actual,
            "decision": "change"
            if actual != row["target_before"]
            else "keep",
            "reason": reason,
            "api_readback": True,
            "reviewed_flag_before": attributes.get("reviewed", False),
            "reviewed_flag_after": attributes.get("reviewed", False),
        }
    )
for change in changes:
    if target(updated_by_id[change["id"]]) != change["target_after"]:
        raise SystemExit("Duplicate-row readback mismatch: " + change["id"])
    change["api_readback"] = True

(D / "live-readback.json").write_text(
    json.dumps(readback, ensure_ascii=False, indent=2) + "\n"
)
(D / "review.json").write_text(
    json.dumps(
        {
            "project": "Deepin Device Manager",
            "batch": "main-resource order 500–599",
            "rows_reviewed": 100,
            "rows_read_back": sum(row["api_readback"] for row in readback),
            "rows": readback,
        },
        ensure_ascii=False,
        indent=2,
    )
    + "\n"
)
(D / "changes.json").write_text(
    json.dumps(changes, ensure_ascii=False, indent=2) + "\n"
)

po = polib.POFile()
po.metadata = {
    "Project-Id-Version": "Deepin Device Manager",
    "PO-Revision-Date": "2026-12-09 23:50+0100",
    "Last-Translator": "Yeager",
    "Language-Team": "Swedish",
    "Language": "sv_SE",
    "MIME-Version": "1.0",
    "Content-Type": "text/plain; charset=UTF-8",
    "Content-Transfer-Encoding": "8bit",
    "Plural-Forms": "nplurals=2; plural=(n != 1);",
}
for row in readback:
    po.append(
        polib.POEntry(
            msgctxt=f"{row['id']}; {row['context']}",
            msgid=row["source"],
            msgstr=row["target_after"],
        )
    )
po.save(str(D / "reviewed-0500-0599.sv.po"))

tmx_root = ET.Element("tmx", version="1.4")
ET.SubElement(
    tmx_root,
    "header",
    creationtool="swedish-tm",
    creationtoolversion="1.0",
    segtype="sentence",
    o_tmf="TMX",
    adminlang="sv",
    srclang="en",
    datatype="PlainText",
)
body = ET.SubElement(tmx_root, "body")
for row in readback:
    tu = ET.SubElement(body, "tu", tuid=row["id"])
    ET.SubElement(tu, "prop", type="component").text = (
        "Transifex / Deepin Device Manager"
    )
    ET.SubElement(tu, "prop", type="context").text = row["context"]
    ET.SubElement(tu, "prop", type="verification-method").text = (
        "Line reviewed; Transifex API readback"
    )
    ET.SubElement(tu, "prop", type="verified-date").text = "2026-12-09"
    for language, segment in (
        ("en", row["source"]),
        ("sv", row["target_after"]),
    ):
        tuv = ET.SubElement(
            tu,
            "tuv",
            {"{http://www.w3.org/XML/1998/namespace}lang": language},
        )
        ET.SubElement(tuv, "seg").text = segment
ET.indent(tmx_root, space="  ")
ET.ElementTree(tmx_root).write(
    D / "sv-transifex-deepin-device-manager-batch-0500-0599.tmx",
    encoding="utf-8",
    xml_declaration=True,
)

for row in local:
    if row["id"] in updated_by_id:
        current = updated_by_id[row["id"]]
        row["target"] = target(current)
        row["reviewed_flag"] = current["attributes"].get("reviewed", False)
(ROOT / "live.json").write_text(
    json.dumps(local, ensure_ascii=False, indent=2) + "\n"
)
snapshot = []
for row in updated:
    snapshot.append(
        {
            "id": row["id"],
            "resource": row["relationships"]["resource"]["data"]["id"],
            "source": row["_source"].get("strings", {}).get("other"),
            "context": row["_source"].get("context") or "",
            "target": target(row),
            "reviewed": row["attributes"].get("reviewed"),
            "origin": row["attributes"].get("origin"),
        }
    )
(ROOT / "live-api-main-and-legacy.json").write_text(
    json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n"
)

canonical_tmx = pathlib.Path(
    "/home/yeager/Dokument/ChatGPT/l10n/tools/swedish-tm/"
    "sv-transifex-deepin-device-manager.tmx"
)
tree = ET.parse(canonical_tmx)
tmx_body = tree.getroot().find("body")
by_tuid = {tu.get("tuid"): tu for tu in tmx_body.findall("tu")}
for row in readback:
    tu = by_tuid.get(row["id"])
    if tu is None:
        tu = ET.SubElement(tmx_body, "tu", tuid=row["id"])
        ET.SubElement(tu, "prop", type="component").text = (
            "Transifex / Deepin Device Manager"
        )
        ET.SubElement(tu, "prop", type="context").text = row["context"]
        ET.SubElement(tu, "prop", type="verification-method").text = (
            "Line reviewed; Transifex API readback"
        )
        ET.SubElement(tu, "prop", type="verified-date").text = "2026-12-09"
        by_tuid[row["id"]] = tu
    for tuv in tu.findall("tuv"):
        language = tuv.attrib.get("{http://www.w3.org/XML/1998/namespace}lang")
        segment = tuv.find("seg")
        if segment is not None and language == "en":
            segment.text = row["source"]
        if segment is not None and language == "sv":
            segment.text = row["target_after"]
for change in changes:
    if change["resource"] != LEGACY:
        continue
    tu = by_tuid.get(change["id"])
    if tu is not None:
        for tuv in tu.findall("tuv"):
            if (
                tuv.attrib.get("{http://www.w3.org/XML/1998/namespace}lang")
                == "sv"
                and tuv.find("seg") is not None
            ):
                tuv.find("seg").text = change["target_after"]
ET.indent(tree, space="  ")
tree.write(canonical_tmx, encoding="utf-8", xml_declaration=True)

manifest_path = ROOT / "manifest.json"
manifest = json.loads(manifest_path.read_text())
all_keys = {(row["source"], row.get("context") or "") for row in local}
reviewed_keys = set()
for path in sorted((ROOT / "batches").glob("*/review.json")):
    for row in json.loads(path.read_text()).get("rows", []):
        reviewed_keys.add((row.get("source", ""), row.get("context") or ""))
reviewed_keys |= {(row["source"], row["context"]) for row in readback}
current_changes = sum(change["resource"] == MAIN for change in changes)
legacy_changes = sum(change["resource"] == LEGACY for change in changes)
manifest.update(
    {
        "total_live_rows": len(local),
        "unique_source_contexts": len(all_keys),
        "reviewed_rows_this_batch": 100,
        "readback_verified": 100,
        "corrections_saved": current_changes,
        "additional_legacy_duplicates_synced": legacy_changes,
        "project_complete": False,
        "unique_source_contexts_reviewed": len(reviewed_keys),
        "rows_read_back": 600,
        "last_batch": "0500-0599",
        "main_resource_rows_reviewed": 600,
        "main_resource_rows_total": 762,
        "project_unique_source_contexts_remaining": len(all_keys - reviewed_keys),
        "project_rows_with_review_coverage": sum(
            (row["source"], row.get("context") or "") in reviewed_keys
            for row in local
        ),
    }
)
manifest["project_rows_remaining_unreviewed"] = (
    len(local) - manifest["project_rows_with_review_coverage"]
)
manifest["corrected_current_rows"] = (
    manifest.get("corrected_current_rows", 0) + current_changes
)
manifest["synced_legacy_rows"] = manifest.get("synced_legacy_rows", 0) + legacy_changes
manifest["api_translation_corrections_saved"] = (
    manifest.get("api_translation_corrections_saved", 0) + len(changes)
)
manifest["rows_reviewed_total"] = manifest["main_resource_rows_reviewed"]
manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")

(D / "targets.txt").write_text(
    "\n".join(row["target_after"] for row in readback) + "\n"
)
(D / "review-receipt.json").write_text(
    json.dumps(
        {
            "project": "Deepin Device Manager",
            "batch": "main-resource order 500–599",
            "rows_reviewed": 100,
            "rows_read_back": 100,
            "corrections": current_changes,
            "legacy_duplicate_syncs": legacy_changes,
            "reviewed_flag_set": False,
            "reviewed_flag_note": "Translator role; no reviewer flag was set.",
            "number_spelling_reference": "https://frageladan.isof.se/faqs/27138",
            "api_readback": True,
        },
        ensure_ascii=False,
        indent=2,
    )
    + "\n"
)
print(
    "reviewed",
    len(readback),
    "corrections",
    current_changes,
    "legacy_syncs",
    legacy_changes,
)
