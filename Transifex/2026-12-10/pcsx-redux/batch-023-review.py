import json
import re
import time
from pathlib import Path
import xml.etree.ElementTree as ET

import polib
import requests

D = Path(__file__).parent
ROOT = Path(__file__).resolve().parents[4]
rows = json.loads((D / "batch-023-candidates.json").read_text())
fixes = {
    "Overdraw heatmap": ("Värmekarta över överritning", "Återger överdraw som upprepad ritning av samma pixelområde."),
    "Mono##Theme name": ("Mono##Theme name", "Bevarar den dolda ImGui-identifieraren efter ##; endast Mono visas."),
    "Create Memory Read Breakpoint": ("Skapa brytpunkt för minnesläsning", "Beskriver den debuggeråtgärd som lägger till en läsbrytpunkt."),
    "Shading language version": ("Version av skuggspråket", "Avser grafikens skuggspråk, till exempel GLSL."),
    "Go to in Memory Editor #%u": ("Öppna i minnesredigeraren #%u", "Naturligt kommando för att öppna adressen; formatplatshållaren bevaras."),
    "Data types can be imported from Ghidra using tools/ghidra_scripts/export_redux.py, which will\ngenerate a redux_data_types.txt file in its folder, or from any text file where each line specifies the\ndata type's name and fields, separated by semi-colons; fields are specified in type-name-size tuples\nwhose elements are separated by commas.\n\nFor example:\n```\nCdlLOC;u_char,minute,1;u_char,second,1;u_char,sector,1;u_char,track,1;\n```\n\nArrays are specified as `type[number]` and pointers as `type *`.": (
        "Datatyper kan importeras från Ghidra med tools/ghidra_scripts/export_redux.py, som\nskapar filen redux_data_types.txt i samma mapp. De kan också importeras från valfri textfil där varje rad anger\ndatatypens namn och fält, åtskilda med semikolon. Fält anges som tupler med typ, namn och storlek,\nvars delar åtskiljs med kommatecken.\n\nExempel:\n```\nCdlLOC;u_char,minute,1;u_char,second,1;u_char,sector,1;u_char,track,1;\n```\n\nArrayer anges som `type[number]` och pekare som `type *`.",
        "Förbättrar flyt och svenska facktermer samt bevarar filnamn, kodexempel, radbrytningar och syntax."),
    "Show CPU Trace": ("Visa CPU-spårningen", "Använder bestämd form för det namngivna spårningsfönstret."),
    "Game-dependent dithering (slow)": ("Spelberoende gitter (långsamt)", "Använder etablerad svensk grafikterm och bevarar samma term genomgående."),
    "Reset symbols map": ("Återställ symbolkartan", "Naturlig bestämd form för symbolkartan."),
    "╳##{}": ("╳##{}", "Bevarar symbolen och den dolda identifierarplatshållaren exakt."),
    "This will activate a gdb-server that you can\nconnect to with any gdb-remote compliant client.\nYou also need to enable the debugger.": ("Det här aktiverar en GDB-server som du kan\nansluta till med en GDB Remote-kompatibel klient.\nDu måste också aktivera felsökaren.", "Förtydligar instruktionen och bevarar alla radslut."),
    "When enabled, the framebuffer will be constantly redrawned using the selected commands, allowing to see the resulting output immediately. This doesn't make sense to have this enabled when: (1) the CPU is running and (2) the GPU logging isn't enabled. Selection of which commands to replay is done using the first checkbox in the logger display below. The [T] button will select all commands for replay from the top and until this command.": (
        "När det här är aktiverat ritas bildbufferten om kontinuerligt med de valda kommandona, så att resultatet visas direkt. Det är ingen mening med att aktivera detta när följande gäller: (1) processorn körs och (2) GPU-loggning är avstängd. Välj vilka kommandon som ska spelas upp med den första kryssrutan i loggvisningen nedan. Knappen [T] väljer alla kommandon från början fram till det här kommandot.",
        "Rättar källtextens oidiomatiska formulering i svensk översättning, behåller villkor och knappfunktion."),
    "Load CPU trace": ("Läs in CPU-spårningen", "Bestämd form för det namngivna spåret."),
    "Out of memory in MsanAlloc\n": ("Minnet tog slut i MsanAlloc\n", "Naturlig feltext och bevarad funktionsidentifierare och radslut."),
    "16-bit read from usable but uninitialized msan memory: %8.8lx\n": ("16-bitars läsning från användbart men oinitierat MSan-minne: %8.8lx\n", "Normaliserar MSan-förkortningen och bevarar platshållaren."),
    'Could not open EXP1:"%s".\n': ("Kunde inte öppna EXP1: ”%s”.\n", "Svenska citattecken och bevarad formatplatshållare och radslut."),
    "Completion###dicr_comp": ("Slutförande###dicr_comp", "Översätter visningstexten och bevarar den dolda ImGui-identifieraren."),
    "This will cause the BIOS to skip the shell,\nwhich may include additional checks.\nAlso will make the boot time substantially\nfaster by not displaying the logo.": ("Det här gör att BIOS hoppar över systemmenyn,\nvilket kan innebära att vissa kontroller hoppas över.\nStarten går också betydligt\nsnabbare eftersom logotypen inte visas.", "Gör BIOS-inställningens effekt tydlig och bevarar radindelningen."),
    "CD-ROM Label: %.32s\n": ("CD-ROM-etikett: %.32s\n", "Svensk sammansättning och bevarad formatplatshållare och radslut."),
    "%.2f FPS (%.2f ms)": ("%.2f bildrutor/s (%.2f ms)", "Skriver ut FPS på svenska och bevarar båda platshållarna."),
    "Compute CRCs": ("Beräkna CRC-summor", "Gör tydligt att CRC är en kontrollsumma."),
    "Reset settings": ("Återställ inställningarna", "Bestämd form för kommandot."),
    "Kernel checker: Jump from 0x%08x to 0x%08x\n": ("Kärnkontroll: hopp från 0x%08x till 0x%08x\n", "Återger logghändelsen som ett hopp och bevarar båda adresserna och radslutet."),
    "Capture": ("Spela in", "Kommandot startar inspelning av GPU-utdata."),
    "Save state slots": ("Sparlägen", "Kort etablerad benämning på emulatorns platser för sparade tillstånd."),
    "The CD-ROM drive timings carry a small\namount of jitter, like a real drive. By default\nit is the same on every run, so a session can be\nreplayed exactly. Enabling this picks a different\nsequence at each power-on.": (
        "CD-ROM-enhetens tider varierar lite,\nprecis som för en riktig enhet. Som standard\när variationen densamma vid varje körning, så en session kan\nspelas upp exakt. Om du aktiverar funktionen väljs en ny\nsekvens varje gång konsolen startas.",
        "Översätter jitter med naturlig beskrivning och bevarar innebörd och femradsindelning."),
    "Pad 1": ("Handkontroll 1", "Pad avser den emulerade spelkontrollen."),
    "Enter the name of your save state here": ("Ange namnet på sparläget här", "Använder kort svensk term för save state."),
    "Break on word write map": ("Bryt vid ordskrivning utanför minneskartan", "Beskriver debuggerhändelsen när en ordskrivning saknas i minneskartan."),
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
previous_review = D / "batch-023-reviewed.json"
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

(D / "batch-023-reviewed.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
(D / "batch-023-readback.json").write_text(json.dumps({
    "project": "pcsx-redux",
    "resource_id": rows[0]["translation_id"].split(":s:")[0],
    "language": "l:sv",
    "reviewed_rows": len(rows),
    "updated_rows": len(changed),
    "verified_rows": len(readback),
    "rows": readback,
}, ensure_ascii=False, indent=2) + "\n")
(D / "batch-023-targets.txt").write_text("\n".join(row["target_new"] for row in rows) + "\n")
(D / "batch-023-plain.txt").write_text("\n".join(row["target_new"] for row in rows) + "\n")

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
(D / "batch-023-reviewed.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
(D / "batch-023-reviewed.sv.po").write_text(po)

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

(D / "batch-023-summary.json").write_text(json.dumps({
    "project": "PCSX Redux",
    "resource": "i18n/pcsx-redux.pot (main)",
    "batch": 23,
    "reviewed_this_batch": len(rows),
    "updated_this_batch": len(changed),
    "verified_by_api": len(readback),
    "reviewed_flag_set": False,
    "proofread_flag_set": False,
    "previous_total_reviewed": 1115,
    "total_reviewed": 1115 + len(rows),
    "source_total": 1266,
    "remaining_unreviewed": 1266 - 1115 - len(rows),
    "format_checks": "pending",
    "qa_pending": True,
}, ensure_ascii=False, indent=2) + "\n")
print(f"REVIEWED={len(rows)} UPDATED={len(changed)} API_READBACK={len(readback)}")
