import json
import re
import time
from pathlib import Path
import xml.etree.ElementTree as ET

import polib
import requests

D = Path(__file__).parent
ROOT = Path(__file__).resolve().parents[4]
rows = json.loads((D / "batch-025-candidates.json").read_text())
fixes = {
    "Enable Debugger": ("Aktivera felsökaren", "Använder bestämd form för den namngivna felsökaren."),
    "%s codecs": ("%s-kodekar", "Använder svensk pluralform och bevarar platshållaren."),
    "Map half reads": ("Mappa 16-bitarsläsningar", "Half avser 16-bitars läsningar i minneskartan."),
    "None - fastest": ("Inget – snabbast", "Översätter None och använder svenskt tankstreck."),
    "Invalid pointer passed to MsanFree: %08x\n": ("Ogiltig pekare skickades till MsanFree: %08x\n", "Naturlig feltext och bevarad formatplatshållare och radslut."),
    "verifier:": ("Verifierare:", "Översätter etiketten för verifierarfältet."),
    "Screenshot saved to {}\n": ("Skärmbilden sparades i {}\n", "Naturlig svensk statusrad och bevarad sökvägsplatshållare."),
    "Go to #": ("Gå till #", "Översätter kommandot och bevarar numreringstecknet."),
    "Copyright (C) 2019-%i PCSX-Redux authors\n": ("© 2019–%i PCSX-Redux-upphovspersoner\n", "Svensk upphovspersonsterm, typografiskt tankstreck och bevarad platshållare."),
    "ISO replace: failed while writing to ISO.\n": ("ISO-ersättning: det gick inte att skriva till ISO-avbildningen.\n", "Förtydligar att skrivningen till skivavbildningen misslyckades."),
    "Unaligned address 0x%08x in SH from 0x%08x\n": ("Ojusterad adress 0x%08x i SH från 0x%08x\n", "Bevarar MIPS-instruktionsnamnet och båda adressplatshållarna."),
    "VRAM viewers": ("VRAM-visare", "Svensk benämning på verktygsfönstren."),
    "Delete All": ("Ta bort alla", "Naturlig kommandotext."),
    "SPU Samples": ("SPU-samplingar", "Samplingsdata från SPU:n."),
    "Drawing area: %u, %u - %u, %u": ("Rityta: %u, %u–%u, %u", "Svensk term och typografiskt intervall; platshållarna bevaras."),
    "Cubic interpolation - better treble": ("Kubisk interpolering – bättre diskant", "Översätter better treble naturligt och använder svenskt tankstreck."),
    "Preload Disk Image files": ("Förladda skivavbildningsfiler", "Översätter disk image med etablerad svensk term."),
    "Gamepad button": ("Handkontrollsknapp", "Använder svensk term för gamepad."),
    "Enable XA decoder": ("Aktivera XA-avkodaren", "Bestämd form för den namngivna avkodaren."),
    "Pad 2": ("Handkontroll 2", "Pad avser den emulerade spelkontrollen."),
    "Idle": ("Viloläge", "Svensk benämning på inaktivt läge i gränssnittet."),
    "Delete Patch?": ("Ta bort ändringen?", "Översätter patch till svenska."),
    "Changeset:": ("Ändringsuppsättning:", "Svensk term för en samling versionsändringar."),
    "Show SPU samples": ("Visa SPU-samplingar", "Samma term som för SPU-samplingar i andra vyer."),
    "24 bits shift": ("24-bitarsförskjutning", "Svensk sammansättning för skiftning av 24 bitar."),
    "Delay slot notch": ("Markering för fördröjningsplats", "Beskriver den visuella markering som visar en MIPS-fördröjningsplats."),
    "Clear log": ("Rensa loggen", "Bestämd form för loggen som rensas."),
    "Open viewer": ("Öppna visaren", "Naturligt kommando för att öppna visningsverktyget."),
    "Link error: {}\n": ("Länkningsfel: {}\n", "Översätter link error i skuggprogramsredigeraren och bevarar platshållaren."),
}

token = next(
    line.split("=", 1)[1].strip()
    for line in (Path.home() / ".config/l10n/transifex.env").read_text().splitlines()
    if line.startswith("TRANSIFEX_TOKEN=")
)
session = requests.Session()
session.headers.update({
    "Authorization": "Bearer " + token,
    "Accept": "application/vnd.api+json",
    "Content-Type": "application/vnd.api+json",
})
base = "https://rest.api.transifex.com/resource_translations/"


def get(row):
    response = session.get(base + row["translation_id"], timeout=60)
    response.raise_for_status()
    return response.json()["data"]


def get_target(data):
    return (data["attributes"].get("strings") or {}).get("other", "")


if len(rows) != 50 or len({row["translation_id"] for row in rows}) != 50:
    raise SystemExit("Candidate set is incomplete or contains duplicate IDs")

current_targets = {}
previous_review = D / "batch-025-reviewed.json"
previous_targets = {}
if previous_review.exists():
    previous_targets = {
        row["translation_id"]: row.get("target_new", row.get("target", ""))
        for row in json.loads(previous_review.read_text())
    }
for row in rows:
    data = get(row)
    current = get_target(data)
    row["target_new"], row["note"] = fixes.get(
        row["source"],
        (row["target"], "Radgranskad mot källtext, källkodskontext och svensk formulering; befintlig översättning fungerar."),
    )
    if current not in {row["target"], row["target_new"], previous_targets.get(row["translation_id"])}:
        raise SystemExit("Candidate target is stale: " + row["translation_id"])
    current_targets[row["translation_id"]] = current


def signatures(text):
    return sorted(re.findall(
        r"%(?:\d+\$)?[-+#0]*(?:\d+|\*)?(?:\.(?:\d+|\*))?[hlLzjt]*[diuoxXfFeEgGaAcspn]|%\{[^}]+\}|##\{[^}]*\}|##[A-Za-z0-9_]+|\{[^{}]*\}",
        text,
    ))


for row in rows:
    if signatures(row["source"]) != signatures(row["target_new"]):
        raise SystemExit("Placeholder mismatch: " + row["source"])
    if row["source"].count("\n") != row["target_new"].count("\n"):
        raise SystemExit("Newline mismatch: " + row["source"])

changed = [row for row in rows if row["target_new"] != row["target"]]
to_update = [row for row in rows if current_targets[row["translation_id"]] != row["target_new"]]
for row in to_update:
    response = session.patch(
        base + row["translation_id"],
        json={"data": {
            "id": row["translation_id"],
            "type": "resource_translations",
            "attributes": {"strings": {"other": row["target_new"]}},
        }},
        timeout=60,
    )
    response.raise_for_status()
    time.sleep(0.2)

readback = []
for row in rows:
    data = get(row)
    actual = get_target(data)
    if actual != row["target_new"]:
        raise SystemExit("API readback mismatch: " + row["translation_id"])
    readback.append({
        "translation_id": row["translation_id"],
        "string_id": row["string_id"],
        "source": row["source"],
        "target_before": row["target"],
        "target_after": actual,
        "verified": True,
        "reviewed_flag": data["attributes"].get("reviewed", False),
        "proofread_flag": data["attributes"].get("proofread", False),
    })

for row in rows:
    row.update(
        translation_readback_verified=True,
        review_decision="changed" if row["target_new"] != row["target"] else "kept",
        reviewed_flag_set=False,
        proofread_flag_set=False,
    )

(D / "batch-025-reviewed.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
(D / "batch-025-readback.json").write_text(json.dumps({
    "project": "pcsx-redux",
    "resource_id": rows[0]["translation_id"].split(":s:")[0],
    "language": "l:sv",
    "reviewed_rows": len(rows),
    "updated_rows": len(changed),
    "verified_rows": len(readback),
    "rows": readback,
}, ensure_ascii=False, indent=2) + "\n")
(D / "batch-025-targets.txt").write_text("\n".join(row["target_new"] for row in rows) + "\n")
(D / "batch-025-plain.txt").write_text("\n".join(row["target_new"] for row in rows) + "\n")

old_po = polib.pofile(str(ROOT / "translations/PCSX-Redux/pcsx-redux-sv-reviewed-20261011.po"))
quote = lambda value: json.dumps(value, ensure_ascii=False)
po = (
    'msgid ""\nmsgstr ""\n'
    '"Project-Id-Version: PCSX Redux\\n"\n'
    '"Language: sv\\n"\n'
    '"MIME-Version: 1.0\\n"\n'
    '"Content-Type: text/plain; charset=UTF-8\\n"\n'
    '"Content-Transfer-Encoding: 8bit\\n"\n'
    '"PO-Revision-Date: 2026-12-10 16:00+0100\\n"\n'
    '"Last-Translator: Swedish review team\\n"\n'
    '"Language-Team: Swedish\\n"\n\n'
)
for row in rows:
    entry = next((entry for entry in old_po if entry.msgid == row["source"]), None)
    row["occurrences"] = entry.occurrences if entry else []
    po += "".join(f"#: {filename}:{line}\n" for filename, line in row["occurrences"])
    po += f"msgctxt {quote(row.get('context') or '')}\nmsgid {quote(row['source'])}\nmsgstr {quote(row['target_new'])}\n\n"
(D / "batch-025-reviewed.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
(D / "batch-025-reviewed.sv.po").write_text(po)

live_path = D / "live-rows.json"
live = json.loads(live_path.read_text())
live_index = {row["translation_id"]: row for row in live}
for row in rows:
    live_index[row["translation_id"]]["target"] = row["target_new"]
live_path.write_text(json.dumps(live, ensure_ascii=False, indent=2) + "\n")

tmx_path = ROOT / "tools/swedish-tm/sv-transifex-pcsx-redux-reviewed-20261210.tmx"
tree = ET.parse(tmx_path)
body = tree.getroot().find("body")
ns = {"xml": "http://www.w3.org/XML/1998/namespace"}
for row in rows:
    unit = next((unit for unit in body if unit.findtext("prop[@type='x-transifex-id']") == row["translation_id"]), None)
    if unit is None:
        unit = ET.SubElement(body, "tu")
        ET.SubElement(unit, "prop", type="x-project").text = "pcsx-redux"
        ET.SubElement(unit, "prop", type="x-resource").text = "i18n/pcsx-redux.pot (main)"
        ET.SubElement(unit, "prop", type="x-transifex-id").text = row["translation_id"]
        ET.SubElement(unit, "prop", type="x-reviewed-by").text = "svlang-assisted-human-line-review"
        for language, text in (("en", row["source"]), ("sv", row["target_new"])):
            variant = ET.SubElement(unit, "tuv", {"{http://www.w3.org/XML/1998/namespace}lang": language})
            ET.SubElement(variant, "seg").text = text
    else:
        unit.find("tuv[@xml:lang='sv']", ns).find("seg").text = row["target_new"]
ET.indent(tree, space="  ")
tree.write(tmx_path, encoding="utf-8", xml_declaration=True)

(D / "batch-025-summary.json").write_text(json.dumps({
    "project": "PCSX Redux",
    "resource": "i18n/pcsx-redux.pot (main)",
    "batch": 25,
    "reviewed_this_batch": len(rows),
    "updated_this_batch": len(changed),
    "verified_by_api": len(readback),
    "reviewed_flag_set": False,
    "proofread_flag_set": False,
    "previous_total_reviewed": 1215,
    "total_reviewed": 1215 + len(rows),
    "source_total": 1266,
    "remaining_unreviewed": 1266 - 1215 - len(rows),
    "format_checks": "pending",
    "qa_pending": True,
}, ensure_ascii=False, indent=2) + "\n")
print(f"REVIEWED={len(rows)} UPDATED={len(changed)} API_READBACK={len(readback)}")
