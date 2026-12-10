import json
import re
import time
from pathlib import Path
import xml.etree.ElementTree as ET

import polib
import requests

D = Path(__file__).parent
ROOT = Path(__file__).resolve().parents[4]
rows = json.loads((D / "batch-024-candidates.json").read_text())
fixes = {
    "How far the emulation runs ahead of the audio device, on top of\none device period: this is how late the sound is behind the picture.\nLower it for less delay; if the sound crackles, raise it.": (
        "Anger hur långt emuleringen ligger före ljudenheten utöver\nen enhetsperiod: så långt släpar ljudet efter bilden.\nSänk värdet för kortare fördröjning. Höj det om ljudet sprakar.",
        "Förklarar inställningens effekt med naturlig svensk formulering och bevarar radsluten."),
    "Known BIOS detected: %s (%08x)\n": ("Känt BIOS hittades: %s (%08x)\n", "Naturlig fel- och statusmeddelandetext med bevarade platshållare."),
    "Data port write: %08x": ("Skrivning till dataporten: %08x", "Gör statusmeddelandets innebörd tydlig och bevarar adressplatshållaren."),
    "Cherry##Theme name": ("Cherry##Theme name", "Bevarar den dolda ImGui-identifieraren efter ##; endast Cherry visas."),
    "Always enable SPU IRQ": ("Aktivera alltid SPU-IRQ", "Svensk verbform med etablerad IRQ-förkortning."),
    "Downmixes stereo to mono.": ("Mixa ned stereoljud till mono.", "Använder svensk term och naturlig verbform."),
    "Missing attribute {} in shader program": ("Attributet {} saknas i skuggprogrammet", "Översätter shader med skuggprogram och gör feltexten naturlig."),
    "Activates the dynamic recompiler CPU core.\nIt is significantly faster than the interpreted CPU,\nhowever it doesn't play nicely with the debugger.\nChanging this setting requires a reboot to take effect.\nThe dynarec core isn't available for all CPUs, so\nthis setting may not have any effect for you.": (
        "Aktiverar processorkärnan med dynamisk omkompilering.\nDen är betydligt snabbare än den tolkande processorkärnan,\nmen fungerar sämre med felsökaren.\nDu måste starta om programmet för att ändringen ska börja gälla.\nKärnan med dynamisk omkompilering stöds inte av alla processorer,\nså inställningen kanske inte påverkar din dator.",
        "Rättar klumpig ordsammansättning och gör CPU- och omstartsinformationen idiomatisk."),
    "Reset frame counter": ("Återställ bildruteräknaren", "Använder svensk term för emulerade bildrutor."),
    "Map byte writes": ("Mappa byteskrivningar", "Följer samma terminologi som Mappa byteläsningar."),
    "Start": ("Starta", "Knapptexten är en handling."),
    "Controller": ("Handkontroll", "Använder svensk term för spelkontrollen."),
    "Loaded CD Image: %s": ("Inläst CD-avbildning: %s", "Naturlig statusetikett med bevarad platshållare."),
    "Typed Debugger": ("Felsökare för datatyper", "Beskriver felsökaren som arbetar med deklarerade datatyper."),
    "Attempted to access COP3 from 0x%08x. Ignored\n": ("Åtkomstförsök till COP3 vid 0x%08x ignorerades\n", "Rättar svensk ordföljd och bevarar adressplatshållaren och radslutet."),
    "Delete Return Patch": ("Ta bort Return-ändringen", "Bevarar namnet på den särskilda Return-ändringen och använder bestämd form."),
    "Decode MDEC videos in B&W": ("Avkoda MDEC-videor i &svartvitt", "Svensk färgbeskrivning utan oavsedd ampersand."),
    "Signed overflow in SUB instruction from 0x%08x!\n": ("Tecknat heltalsöverflöde i SUB-instruktion vid 0x%08x!\n", "Använder svensk term för signed integer overflow."),
    "Clear Undo buffer": ("Rensa ångringsbufferten", "Bestämd form för bufferten som rensas."),
    "Sample": ("Samplingsvärde", "Avser ett enskilt ljudsamplingsvärde i SPU-visningen."),
    "Filter": ("Filter", "Etiketten avser ett filterfält, inte kommandot filtrera."),
    "The capture starts at the next vsync, with the full VRAM and GPU state.": ("Inspelningen börjar vid nästa vertikala synkronisering och innehåller hela VRAM- och GPU-tillståndet.", "Använder inspelning konsekvent och förtydligar vad som tas med."),
    "Taken after the next step, which is its delay slot.": ("Hämtas efter nästa steg, som är fördröjningsinstruktionen.", "Återger MIPS-instruktionens delay slot med svensk fackterm."),
    "Edit value of {}": ("Redigera värdet för {}", "Naturlig svensk formulering och bevarad platshållare."),
    "Configure Shaders": ("Konfigurera skuggprogram", "Översätter shader med skuggprogram."),
    "Rewind capture interval (frames; 0 = disabled)": ("Intervall mellan återspolningsbilder (bildrutor; 0 = av)", "Förtydligar intervallet mellan fångade bildrutor."),
    "Patching is only available in Interpreted CPU mode": ("Kodändringar är bara möjliga i tolkat processorläge", "Förtydligar att ändringen gäller kod och översätter CPU."),
    "Enable Alpha channel view": ("Aktivera alfakanalvisning", "Kort svensk sammansättning för visning av alfakanalen."),
    "Go to primitive##{}": ("Gå till primitiven##{}", "Översätter grafiktermen och bevarar den dolda platshållaren."),
    "The input is too short.": ("Inmatningen är för kort.", "Använder svensk term för input."),
    "Sample starts come from key on events. Enable the SPU logger to collect them.": ("Samplingsstarter hämtas från tonanslag. Aktivera SPU-loggaren för att samla in dem.", "Översätter key-on events utifrån ljudkontexten, inte som tangenttryckningar."),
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
previous_review = D / "batch-024-reviewed.json"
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

(D / "batch-024-reviewed.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
(D / "batch-024-readback.json").write_text(json.dumps({
    "project": "pcsx-redux",
    "resource_id": rows[0]["translation_id"].split(":s:")[0],
    "language": "l:sv",
    "reviewed_rows": len(rows),
    "updated_rows": len(changed),
    "verified_rows": len(readback),
    "rows": readback,
}, ensure_ascii=False, indent=2) + "\n")
(D / "batch-024-targets.txt").write_text("\n".join(row["target_new"] for row in rows) + "\n")
(D / "batch-024-plain.txt").write_text("\n".join(row["target_new"] for row in rows) + "\n")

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
(D / "batch-024-reviewed.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
(D / "batch-024-reviewed.sv.po").write_text(po)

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

(D / "batch-024-summary.json").write_text(json.dumps({
    "project": "PCSX Redux",
    "resource": "i18n/pcsx-redux.pot (main)",
    "batch": 24,
    "reviewed_this_batch": len(rows),
    "updated_this_batch": len(changed),
    "verified_by_api": len(readback),
    "reviewed_flag_set": False,
    "proofread_flag_set": False,
    "previous_total_reviewed": 1165,
    "total_reviewed": 1165 + len(rows),
    "source_total": 1266,
    "remaining_unreviewed": 1266 - 1165 - len(rows),
    "format_checks": "pending",
    "qa_pending": True,
}, ensure_ascii=False, indent=2) + "\n")
print(f"REVIEWED={len(rows)} UPDATED={len(changed)} API_READBACK={len(readback)}")
