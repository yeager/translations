import json
import re
import time
from pathlib import Path
import xml.etree.ElementTree as ET

import polib
import requests

D = Path(__file__).parent
ROOT = Path(__file__).resolve().parents[4]
rows = json.loads((D / "batch-021-candidates.json").read_text())
fixes = {
    "Go to in Memory Editor": ("Öppna i minnesredigeraren", "Menykommandot öppnar minnesredigeraren vid den valda adressen."),
    "Still in flight: the next step writes it to the register.": ("Instruktionen körs fortfarande: nästa steg skriver värdet till registret.", "Förklarar att instruktionen ännu inte slutförts och att nästa steg uppdaterar registret."),
    "Could not open OpenBIOS fallback. Things won't work properly.\nAdd a valid BIOS in the configuration and hard reset.\n": ("Kunde inte öppna reservversionen av OpenBIOS. Programmet kommer inte att fungera som det ska.\nLägg till ett giltigt BIOS i konfigurationen och gör en hård omstart.\n", "Rättar den oidiomatiska sammansättningen fallback och bevarar radsluten."),
    "OpenGL error reporting severity": ("Allvarlighetsgrad för rapportering av OpenGL-fel", "Gör tydligt att inställningen gäller felrapporteringens allvarlighetsgrad."),
    "Step out (no callstack)": ("Stega ut (ingen anropsstack)", "Översätter callstack med svensk debuggerterm."),
    "Exec": ("Exekvering", "Beskriver brytpunktstypen för exekvering av instruktioner."),
    "Go to in Assembly": ("Visa i assemblerfönstret", "Kommandot visar den valda adressen i assemblerfönstret."),
    "Resume": ("Fortsätt", "Naturlig kommandotext när emuleringen eller loggningen återupptas."),
    "%i texel reads": ("%i texelavläsningar", "Svensk sammansättning för läsningar av texelvärden; platshållaren bevaras."),
    "Memory Card 1 inserted": ("Minneskort 1 isatt", "Översätter inserted korrekt för ett kort som anslutits till konsolen."),
    "Olive##Theme name": ("Olive##Theme name", "Bevarar den dolda ImGui-identifieraren efter ##; endast Olive visas."),
    "Hex Editor - {}": ("Hexredigerare – {}", "Svensk titel med tankstreck och oförändrad platshållare."),
    "Reimport data types from updated file": ("Importera om datatyper från den uppdaterade filen", "Naturlig svensk kommandotext."),
    "Demangle C++": ("Avkoda C++-symbolnamn", "Beskriver att kompilerade C++-symbolnamn görs läsbara."),
    "Add read breakpoint##{}{}": ("Lägg till läsbrytpunkt##{}{}", "Översätter synlig text men bevarar båda dolda platshållarna."),
    "Patch in NOP": ("Ersätt med NOP", "Beskriver att instruktionen ersätts med NOP i assemblerfönstrets patchkommando."),
    "Encountered reserved opcode from 0x%08x, firing an exception\n": ("Påträffade en reserverad opkod vid 0x%08x; ett undantag utlöses\n", "Korrigerar grammatiken och bevarar formatplatshållaren och radslutet."),
    "Vertical range (GP1(07h)): %d - %d": ("Vertikalt intervall (GP1(07h)): %d–%d", "Skriver intervallet med svenskt tankstreck och bevarar registerbeteckningarna och platshållarna."),
    "Map byte reads": ("Mappa byteläsningar", "Kort inställningsetikett för att ta med byteläsningar i minneskartan."),
    "16-bit write to unknown address: %8.8lx\n": ("16-bitars skrivning till okänd adress: %8.8lx\n", "Svensk term och bevarad formatplatshållare och radslut."),
    "Emulation speed, applied at the audio sink (the master clock).\n1 = realtime, N = N times faster. Frames are skipped, not resampled, so pitch is preserved.\n0 or less = unbounded: run as fast as the host allows.": (
        "Emuleringshastighet vid ljudutgången (huvudklockan).\n1 = realtid, N = N gånger snabbare. Bildrutor hoppas över i stället för att omsamplas, så tonhöjden bevaras.\n0 eller mindre = obegränsad: kör så snabbt som värddatorn tillåter.",
        "Förtydligar ljudutgång, bildrutor och obegränsad hastighet; styckeindelningen bevaras."),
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
previous_review = D / "batch-021-reviewed.json"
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

(D / "batch-021-reviewed.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
(D / "batch-021-readback.json").write_text(json.dumps({
    "project": "pcsx-redux",
    "resource_id": rows[0]["translation_id"].split(":s:")[0],
    "language": "l:sv",
    "reviewed_rows": len(rows),
    "updated_rows": len(changed),
    "verified_rows": len(readback),
    "rows": readback,
}, ensure_ascii=False, indent=2) + "\n")
(D / "batch-021-targets.txt").write_text("\n".join(row["target_new"] for row in rows) + "\n")
(D / "batch-021-plain.txt").write_text("\n".join(row["target_new"] for row in rows) + "\n")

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
(D / "batch-021-reviewed.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
(D / "batch-021-reviewed.sv.po").write_text(po)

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

(D / "batch-021-summary.json").write_text(json.dumps({
    "project": "PCSX Redux",
    "resource": "i18n/pcsx-redux.pot (main)",
    "batch": 21,
    "reviewed_this_batch": len(rows),
    "updated_this_batch": len(changed),
    "verified_by_api": len(readback),
    "reviewed_flag_set": False,
    "proofread_flag_set": False,
    "previous_total_reviewed": 1015,
    "total_reviewed": 1015 + len(rows),
    "source_total": 1266,
    "remaining_unreviewed": 1266 - 1015 - len(rows),
    "format_checks": "pending",
    "qa_pending": True,
}, ensure_ascii=False, indent=2) + "\n")
print(f"REVIEWED={len(rows)} UPDATED={len(changed)} API_READBACK={len(readback)}")
