import json
import re
import time
from pathlib import Path
import xml.etree.ElementTree as ET

import polib
import requests

D = Path(__file__).parent
ROOT = Path(__file__).resolve().parents[4]
rows = json.loads((D / "batch-020-candidates.json").read_text())
fixes = {
    "Select seek color": ("Välj sökfärg", "Kort menytext för färgen som markerar sökpositionen i CD-avbildningsvisaren."),
    "FunctionBreakpoints": ("FunctionBreakpoints", "Bevarar den dolda ImGui-tabellidentifieraren; den visas inte i gränssnittet."),
    "Dracula##Theme name": ("Dracula##Theme name", "Bevarar ImGui:s dolda identifierare efter ##; endast Dracula visas."),
    "%s (%dKB)": ("%s (%d KiB)", "Visar storleken i kibibyte; källkoden dividerar byte med 1024."),
    "Track": ("Spår", "Kolumnrubrik i listan över spår i en skivavbildning."),
    "Cache files": ("Mellanlagra filer", "Knapp som startar filcachning; uttryckt som en handling."),
    "Map word writes": ("Mappa ordskrivningar", "Kort kryssruteetikett för att ta med 16-bitars skrivningar i minneskartan."),
    "RAM Shader Editor": ("Skuggprogramredigerare för RAM", "Använder svensk term för shader i grafikredigeraren."),
    "Disassembly Failed.\nCheck Logs": ("Disassembleringen misslyckades.\nKontrollera loggarna", "Svensk term för disassembly och bevarad två-radig dialogrubrik."),
    "Dump save state proto schema": ("Skriv ut protoschemat för sparat tillstånd", "Gör felsökningskommandots handling tydlig på svenska."),
    "16-bit read from unusable msan memory: %8.8lx\n": ("16-bitars läsning från oanvändbart MSan-minne: %8.8lx\n", "Normaliserar MSan-förkortningen och bevarar formatplatshållare och radslut."),
    "Write 16 map": ("Omappad 16-bitars skrivning", "Händelsen utlöses när en 16-bitars skrivning saknas i minneskartan."),
    "A size of -1 takes the rest.": ("Storleken −1 omfattar återstående data.", "Förklarar att storleken −1 betyder att resten används."),
    "Dithering: %s": ("Gitter: %s", "Använder etablerad svensk grafikterm och bevarar platshållaren."),
    "Select read highlight color": ("Välj markeringsfärg för läsning", "Tydlig menytext för färgen på läsmarkeringar."),
    "%.2f ms audio buffer (%i frames)": ("Ljudbuffert: %.2f ms (%i ljudramar)", "Frames avser samplingsramar i ljudbufferten; båda platshållarna bevaras."),
    "SIO1 Debug": ("SIO1-felsökning", "Svensk fackterm och korrekt sammansättning."),
    "GPU Logger": ("GPU-loggare", "Svensk benämning på verktygsfönstret."),
    "Show Output Shader Editor": ("Visa redigeraren för utdata-skuggprogram", "Översätter shader med skuggprogram."),
    "An update is available.\nClick 'Update' to download it. While the update can be\ndownloaded, it won't be applied automatically. You will\nhave to install it manually, the way you previously did.\nPCSX-Redux will quit once the update is downloaded.\n\nClick 'Download' to use your browser to download\nthe update and manually apply it.": (
        "En uppdatering finns tillgänglig.\nKlicka på ”Uppdatera” för att hämta den. Den kan\nhämtas, men installeras inte automatiskt. Du måste\ninstallera den manuellt på samma sätt som tidigare.\nPCSX-Redux avslutas när hämtningen är klar.\n\nKlicka på ”Hämta” för att hämta uppdateringen i\nwebbläsaren och installera den manuellt.",
        "Rättar den felaktiga översättningen av Download och gör uppdateringsinstruktionen idiomatisk."),
    "The GDB server will start tracing its\nprotocol into the logs, which can be helpful to debug\nthe gdb server system itself.": (
        "GDB-servern börjar logga sin\nkommunikation. Det kan hjälpa till att felsöka\nsjälva GDB-servern.", "Förklarar loggningen naturligt på svenska; bevarar tre rader och avslutande radslut."),
    "Emulates an installed 8MB system,\ninstead of the normal 2MB. Useful for working\nwith development binaries and games.": (
        "Emulerar ett system med 8 MB installerat minne i stället\nför normala 2 MB. Användbart vid utveckling\nav program och spel.", "Skriver ut enheter med mellanrum och gör beskrivningen naturlig på svenska."),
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
previous_review = D / "batch-020-reviewed.json"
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

(D / "batch-020-reviewed.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
(D / "batch-020-readback.json").write_text(json.dumps({
    "project": "pcsx-redux",
    "resource_id": rows[0]["translation_id"].split(":s:")[0],
    "language": "l:sv",
    "reviewed_rows": len(rows),
    "updated_rows": len(changed),
    "verified_rows": len(readback),
    "rows": readback,
}, ensure_ascii=False, indent=2) + "\n")
(D / "batch-020-targets.txt").write_text("\n".join(row["target_new"] for row in rows) + "\n")
(D / "batch-020-plain.txt").write_text("\n".join(row["target_new"] for row in rows) + "\n")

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
(D / "batch-020-reviewed.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
(D / "batch-020-reviewed.sv.po").write_text(po)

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

(D / "batch-020-summary.json").write_text(json.dumps({
    "project": "PCSX Redux",
    "resource": "i18n/pcsx-redux.pot (main)",
    "batch": 20,
    "reviewed_this_batch": len(rows),
    "updated_this_batch": len(changed),
    "verified_by_api": len(readback),
    "reviewed_flag_set": False,
    "proofread_flag_set": False,
    "previous_total_reviewed": 965,
    "total_reviewed": 965 + len(rows),
    "source_total": 1266,
    "remaining_unreviewed": 1266 - 965 - len(rows),
    "format_checks": "pending",
    "qa_pending": True,
}, ensure_ascii=False, indent=2) + "\n")
print(f"REVIEWED={len(rows)} UPDATED={len(changed)} API_READBACK={len(readback)}")
