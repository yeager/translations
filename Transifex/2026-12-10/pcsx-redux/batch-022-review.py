import json
import re
import time
from pathlib import Path
import xml.etree.ElementTree as ET

import polib
import requests

D = Path(__file__).parent
ROOT = Path(__file__).resolve().parents[4]
rows = json.loads((D / "batch-022-candidates.json").read_text())
fixes = {
    "16-bit write to unusable msan memory: %8.8lx\n": ("16-bitars skrivning till oanvändbart MSan-minne: %8.8lx\n", "Normaliserar MSan-förkortningen och bevarar formatplatshållaren."),
    "Debug": ("Felsökning", "Namn på menyn med debuggerkommandon."),
    "Clear": ("Rensa", "Kort kommandotext för att rensa listor, konsolutdata eller minnesinnehåll."),
    "Step": ("Stega", "Kommandoknapp för att stega GPU-inspelningen."),
    "Mouse sensitivity X": ("Musens X-känslighet", "Naturlig svensk etikett för musens horisontella känslighet."),
    "Expanded": ("Utökad", "Färgutdataformat som visar utökade färgvärden."),
    "VRAM breakpoint %i triggered: %.*s did a %s intersecting %ix%i at %i,%i - PC = 0x%08x\n": (
        "VRAM-brytpunkt %i utlöstes: %.*s utförde en %s som överlappar området %ix%i vid %i,%i – PC = 0x%08x\n",
        "Gör GPU-händelsens överlapp tydlig och bevarar samtliga formatplatshållare och radslut."),
    "Output mode: %s": ("Utmatningsläge: %s", "Rättar den felaktiga bindestreckssammansättningen."),
    "Offscreen Render": ("Rendera utanför bildskärmen", "Beskriver den separata renderingsvyn."),
    "Signed overflow in ADDI instruction from 0x%08x!\n": ("Tecknat heltalsöverflöde i ADDI-instruktion vid 0x%08x!\n", "Använder svensk term för signed integer overflow och bevarar adressplatshållaren."),
    "Go to CLUT##{}": ("Gå till färgtabell##{}", "Översätter CLUT som färgtabell och bevarar den dolda platshållaren."),
    "When enabled, hovering a command in the logger view will highlight it in the vram display. Individual commands can be selected for highlight by using the second checkbox in the logger view. The [B] and [E] buttons can be used to specify the beginning and the end of a span of commands to highlight.": (
        "När det här är aktiverat markeras ett kommando i VRAM-visningen när du håller muspekaren över det i loggvisningen. Du kan markera enskilda kommandon med den andra kryssrutan i loggvisningen. Knapparna [B] och [E] anger början respektive slutet på ett intervall av kommandon som ska markeras.",
        "Förbättrar flyt och begriplighet och behåller funktionens alla instruktioner."),
    "Break on word read map": ("Bryt vid läsning av ord utanför minneskartan", "Beskriver debuggerhändelsen när en ordläsning saknas i minneskartan."),
    "HW Registers": ("Maskinvaruregister", "Använder svensk IT-term för hardware."),
    "The viewer failed, see the Lua console.": ("Visningsverktyget misslyckades. Se Lua-konsolen.", "Svensk och tydlig feltext."),
    "8-bit write to unknown address: %8.8lx\n": ("8-bitars skrivning till okänd adress: %8.8lx\n", "Svensk enhetsform och bevarad formatplatshållare och radslut."),
    "Dithering tables are cached in memory for faster processing. Dithering will be done much faster, at the cost of a 512MB cache.": ("Gittertabeller lagras i minnet för snabbare bearbetning. Gitterberäkningen går då mycket snabbare, men det kräver 512 MB cacheminne.", "Använder etablerad svensk grafikterm, korrekt mellanrum i MB och tydlig kostnad."),
    "Frame {}###FrameCounterNode": ("Bildruta {}###FrameCounterNode", "Översätter den synliga etiketten och bevarar ImGui:s dolda identifierare."),
    "The SPU is not initialized.": ("SPU:n är inte initierad.", "Korrigerar svensk bestämd form."),
    "Pad configuration": ("Handkontrollsinställningar", "Pad avser den emulerade spelkontrollen."),
    "Computer button mapping": ("Mappning av tangentbordsknappar", "Förtydligar att datorns knappar avser tangentbordets knappmappning."),
    "Rejected allocator descriptor at %8.8lx: %s\n": ("Allokeringsbeskrivning vid %8.8lx avvisades: %s\n", "Rättar svensk ordföljd och bevarar båda platshållarna och radslutet."),
    "Handlers info at %08x": ("Information om hanterarna vid %08x", "Gör felsökningsetiketten naturlig och bevarar adressplatshållaren."),
    "Use cached dithering tables": ("Använd mellanlagrade gittertabeller", "Översätter både cached och dithering till svenska."),
    "Allow mouse capture toggle": ("Tillåt att musfångsten slås på och av", "Återger att inställningen tillåter växling av musfångst."),
    "SharedMem failed to share memory for wram, falling back to memory alloc\n": ("SharedMem kunde inte dela minnet för wram; använder minnesallokering i stället\n", "Förtydligar reservåtgärden och bevarar identifierare och radslut."),
    "Locale": ("Språk", "Kort och begriplig etikett för val av gränssnittsspråk."),
    "Attempted unaligned JALR to 0x%08x from 0x%08x, firing exception!\n": ("Försökte utföra ojusterad JALR till 0x%08x från 0x%08x; undantag utlöses!\n", "Rättar grammatiken och bevarar båda adressplatshållarna och radslutet."),
    "Display": ("Visning", "Etikett ovanför valet mellan globala värden, stack och register i Lua-inspektören."),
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
previous_review = D / "batch-022-reviewed.json"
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

(D / "batch-022-reviewed.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
(D / "batch-022-readback.json").write_text(json.dumps({
    "project": "pcsx-redux",
    "resource_id": rows[0]["translation_id"].split(":s:")[0],
    "language": "l:sv",
    "reviewed_rows": len(rows),
    "updated_rows": len(changed),
    "verified_rows": len(readback),
    "rows": readback,
}, ensure_ascii=False, indent=2) + "\n")
(D / "batch-022-targets.txt").write_text("\n".join(row["target_new"] for row in rows) + "\n")
(D / "batch-022-plain.txt").write_text("\n".join(row["target_new"] for row in rows) + "\n")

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
(D / "batch-022-reviewed.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
(D / "batch-022-reviewed.sv.po").write_text(po)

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

(D / "batch-022-summary.json").write_text(json.dumps({
    "project": "PCSX Redux",
    "resource": "i18n/pcsx-redux.pot (main)",
    "batch": 22,
    "reviewed_this_batch": len(rows),
    "updated_this_batch": len(changed),
    "verified_by_api": len(readback),
    "reviewed_flag_set": False,
    "proofread_flag_set": False,
    "previous_total_reviewed": 1065,
    "total_reviewed": 1065 + len(rows),
    "source_total": 1266,
    "remaining_unreviewed": 1266 - 1065 - len(rows),
    "format_checks": "pending",
    "qa_pending": True,
}, ensure_ascii=False, indent=2) + "\n")
print(f"REVIEWED={len(rows)} UPDATED={len(changed)} API_READBACK={len(readback)}")
