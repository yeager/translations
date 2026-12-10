import json
import re
import time
from pathlib import Path
import xml.etree.ElementTree as ET

import polib
import requests

D = Path(__file__).parent
ROOT = Path(__file__).resolve().parents[4]
rows = json.loads((D / "batch-018-candidates.json").read_text())

fixes = {
    "Full window render": ("Rendera över hela fönstret", "Naturlig instruktion för renderingsläget; beskriver att hela fönsterytan renderas."),
    "Decay half-life (ms)": ("Halveringstid för avklingning (ms)", "Svensk teknisk formulering för decay half-life."),
    "ISO extract: failed while reading ISO data.\n": ("ISO-extrahering: misslyckades vid läsning av ISO-data.\n", "Naturligare felmeddelande; källans kolon och radslut bevaras."),
    "read": ("läsning", "Loggtyp för en läsoperation; substantivformen passar bättre än imperativet läs."),
    "Pauses emulation when a command reads from or writes to one of these VRAM rectangles. Handy to catch the texture upload that stomped an area, since those are hard to spot in a frame that redraws everything. The command that triggered gets highlighted in the logger view below. Note the footprints are unclipped, so a primitive that ends up entirely outside the drawing area still counts as a write.": (
        "Pausar emuleringen när ett kommando läser från eller skriver till någon av dessa VRAM-rektanglar. Det är användbart för att hitta texturuppladdningen som skrev över ett område, eftersom det annars kan vara svårt att upptäcka i en bildruta som ritas om helt. Kommandot som utlöste pausen markeras i loggvisningen nedan. Observera att rektanglarnas gränser inte klipps mot ritytan, så även en primitiv som hamnar helt utanför ritytan räknas som en skrivning.",
        "Förtydligar vad som pausar emuleringen och ersätter den missvisande översättningen av footprints med rektanglarnas gränser."),
    "Guncon (Unimplemented)": ("Guncon (saknar stöd)", "Bevarar produktnamnet och uttrycker att funktionen saknar stöd utan böjningsproblem."),
    "State saved to {}": ("Tillståndet sparades i {}", "Naturligt svenskt meddelande om var sparatillståndet skrevs; platshållaren bevaras."),
    "Resolution: %s x %s, %s, %s": ("Upplösning: %s × %s, %s, %s", "Använder svensk typografisk multiplikationssymbol; alla formatplatshållare bevaras."),
    "Keyboard Right": ("Högerpil", "Följer de granskade riktningsknapparna Uppåtpil och Nedåtpil."),
    "Show GPU dump recorder / player": ("Visa verktyg för inspelning och uppspelning av GPU-fångster", "Beskriver båda funktionerna idiomatiskt och följer den granskade termen GPU-fångst."),
    "<gap {} sectors>": ("<lucka: {} sektorer>", "Kort och grammatiskt format för en lucka i ISO-avbildningens sektorer."),
    "Output Video": ("Videoutmatning", "Etablerad svensk sammansättning för video output."),
    "Word": ("Ord", "Minnesåtkomstens storleksetikett; Word är ett maskinord, inte det engelska ordet."),
    "Export Memory Card file": ("Exportera minneskortsfil", "Sammansättningen minneskort följer etablerad svensk stavning."),
    "OpenBIOS detected (%08x)\n": ("OpenBIOS identifierades (%08x)\n", "Svensk loggformulering; produktnamn, hexadecimalt format och radslut bevaras."),
    "UI Configuration": ("Konfiguration av användargränssnittet", "Tydlig och idiomatisk svensk benämning."),
    "Open GPU dump": ("Öppna GPU-fångst", "Följer den granskade termen GPU-fångst i dialogen för dumpfiler."),
    "File": ("Arkiv", "Arkiv är vedertagen svensk menyterm för File; samma källsträng används även i filvyn."),
    "ISO extract: failed to open source region.\n": ("ISO-extrahering: kunde inte öppna källområdet.\n", "Tydlig svensk feltext; radslut bevaras."),
    "Ok": ("OK", "Svensk versalisering av knapptexten OK."),
    "Map word reads": ("Mappa ordläsningar", "Följer terminologin i de parallella etiketterna Mappa halvordsskrivningar."),
    "Break on byte read map": ("Bryt vid läsning av byte enligt minneskartan", "Följer de tidigare granskade etiketterna för läsning och skrivning enligt minneskartan."),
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

# Recheck every candidate against the live API before writing any translations.
current_targets = {}
previous_review = D / "batch-018-reviewed.json"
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
        (row["target"], "Radgranskad mot källtext, användningskontext och svensk formulering; befintlig översättning fungerar."),
    )
    if current not in {row["target"], row["target_new"], previous_targets.get(row["translation_id"])}:
        raise SystemExit("Candidate target is stale: " + row["translation_id"])
    current_targets[row["translation_id"]] = current


def signatures(text):
    return sorted(re.findall(
        r"%(?:\d+\$)?[-+#0]*(?:\d+|\*)?(?:\.(?:\d+|\*))?[hlLzjt]*[diuoxXfFeEgGaAcspn]|%\{[^}]+\}|##\{[^}]*\}|\{[^{}]*\}",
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

(D / "batch-018-reviewed.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
(D / "batch-018-readback.json").write_text(json.dumps({
    "project": "pcsx-redux",
    "resource_id": rows[0]["translation_id"].split(":s:")[0],
    "language": "l:sv",
    "reviewed_rows": len(rows),
    "updated_rows": len(changed),
    "verified_rows": len(readback),
    "rows": readback,
}, ensure_ascii=False, indent=2) + "\n")
(D / "batch-018-targets.txt").write_text("\n".join(row["target_new"] for row in rows) + "\n")
(D / "batch-018-plain.txt").write_text("\n".join(row["target_new"] for row in rows) + "\n")

old_po = polib.pofile(str(ROOT / "translations/PCSX-Redux/pcsx-redux-sv-reviewed-20261011.po"))
quote = lambda value: json.dumps(value, ensure_ascii=False)
po = (
    'msgid ""\nmsgstr ""\n'
    '"Project-Id-Version: PCSX Redux\\n"\n'
    '"Language: sv\\n"\n'
    '"MIME-Version: 1.0\\n"\n'
    '"Content-Type: text/plain; charset=UTF-8\\n"\n'
    '"Content-Transfer-Encoding: 8bit\\n"\n\n'
)
for row in rows:
    entry = next((entry for entry in old_po if entry.msgid == row["source"]), None)
    row["occurrences"] = entry.occurrences if entry else []
    po += "".join(f"#: {filename}:{line}\n" for filename, line in row["occurrences"])
    po += f"msgctxt {quote(row.get('context') or '')}\nmsgid {quote(row['source'])}\nmsgstr {quote(row['target_new'])}\n\n"
(D / "batch-018-reviewed.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
(D / "batch-018-reviewed.sv.po").write_text(po)

# Keep the full current snapshot and translation memory aligned with reviewed API rows.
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

(D / "batch-018-summary.json").write_text(json.dumps({
    "project": "PCSX Redux",
    "resource": "i18n/pcsx-redux.pot (main)",
    "batch": 18,
    "reviewed_this_batch": len(rows),
    "updated_this_batch": len(changed),
    "verified_by_api": len(readback),
    "reviewed_flag_set": False,
    "proofread_flag_set": False,
    "previous_total_reviewed": 865,
    "total_reviewed": 865 + len(rows),
    "source_total": 1266,
    "remaining_unreviewed": 1266 - 865 - len(rows),
    "format_checks": "pending",
    "qa_pending": True,
}, ensure_ascii=False, indent=2) + "\n")
print(f"REVIEWED={len(rows)} UPDATED={len(changed)} API_READBACK={len(readback)}")
