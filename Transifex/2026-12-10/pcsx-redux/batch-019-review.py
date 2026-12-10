import json
import re
import time
from pathlib import Path
import xml.etree.ElementTree as ET

import polib
import requests

D = Path(__file__).parent
ROOT = Path(__file__).resolve().parents[4]
rows = json.loads((D / "batch-019-candidates.json").read_text())
fixes = {
    "Polygon rendering mode": ("Renderingsläge för polygoner", "Naturlig svensk benämning på inställningen för polygonernas renderingsläge."),
    "MSAN Viewer": ("MSan-visare", "Normaliserar sanitizer-förkortningen MSan och bevarar produktnamnet."),
    "Output": ("Utdata", "Svensk datorterm för output i användargränssnittet."),
    "Show HW Registers": ("Visa maskinvaruregister", "Använder den svenska IT-termen maskinvara."),
    "Exec Color Picker": ("Färgväljare för exekvering", "Beskriver färgväljaren för exekveringsmarkeringar i minnesvisaren."),
    "Misc hardware": ("Övrig maskinvara", "Rättar kongruens och använder svensk term för hardware."),
    "Pause emulation": ("Pausa emuleringen", "Naturlig knapptext med bestämd form."),
    "When enabled, pressing CTRL and ALT will toggle the setting above, raw input": (
        "När det här är aktiverat kan du slå på och av rå musinmatning med CTRL+ALT",
        "Återger hjälptxtens avsedda funktion i sammanhanget; källans engelska formulering är grammatiskt trasig."),
    "ISO replace: failed to open replacement file.\n": ("ISO-ersättning: kunde inte öppna ersättningsfilen.\n", "Naturligt felmeddelande; radslut bevaras."),
    "OpenGL GPU Debugger": ("OpenGL-GPU-felsökare", "Sätter ut ett bindestreck mellan akronymen och sammansättningen."),
    "Write rate: %s": ("Skrivhastighet: %s", "Hastighet beskriver överföringstakt bättre än frekvens."),
    "Delete##patches": ("Ta bort##patches", "Översätter knapptexten men bevarar ImGui:s dolda identifierare."),
    "Horizontal range (GP1(06h)): %d - %d": ("Horisontellt intervall (GP1(06h)): %d–%d", "Skriver talintervallet med svenskt tankstreck och bevarar platshållarna."),
    "Could not open BIOS:\"%s\". Retrying with the OpenBIOS\n": ("Kunde inte öppna BIOS: ”%s”. Försöker igen med OpenBIOS\n", "Svenska citattecken; BIOS-namn, platshållare och radslut bevaras."),
    "Export CPU trace as text": ("Exportera CPU-spårningen som text", "Naturlig svensk formulering för export av en spårningslogg."),
    "<DIR>": ("<KAT>", "Kort svensk förkortning för katalog i filsystemsvyn."),
    "Write 8 map": ("Omappad 8-bitars skrivning", "Källkoden utlöser detta när en byte-skrivning saknas i minneskartan."),
    "Read Color Picker": ("Färgväljare för läsning", "Beskriver färgväljaren för läsmarkeringar i minnesvisaren."),
    "Show GPU logger": ("Visa GPU-loggaren", "Översätter verktygsnamnet, inte loggposterna."),
    "Unknown command for pad: %02X\n": ("Okänt handkontrollkommando: %02X\n", "Pad avser spelkontroll; grammatiken och kommandots betydelse blir tydliga."),
    "Enable, then X, Y, width, height:": ("Aktivera och ange sedan X, Y, bredd och höjd:", "Tydlig instruktion; koordinatnamnen bevaras."),
    "Break on byte write map": ("Bryt vid skrivning av byte utanför minneskartan", "Beskriver villkoret i debuggern: skrivningen saknas i minneskartan."),
    "100% Back - 100% Front": ("100 % bakgrund − 100 % förgrund", "Översätter GPU-blandningslägets bakgrund och förgrund och skiljer subtraktion från bindestreck."),
    "No dithering (fastest)": ("Inget gitter (snabbast)", "Använder den etablerade svenska IT-termen gitter och korrekt superlativ."),
    "Game-dependent dithering (slow)": ("Spelberoende gitter (långsamt)", "Använder samma term som i de andra dithering-lägena."),
    "Always dither g-shaded polygons (slowest)": ("Använd alltid gitter för Gouraud-skuggade polygoner (långsammast)", "Översätter dither med gitter och g-shaded med den etablerade termen Gouraud-skuggad."),
    "Dithering": ("Gitter", "Samma svenska IT-term som i GPU:ns dithering-lägen."),
    "Soft GPU configuration": ("Inställningar för programvaru-GPU", "Förtydligar att Soft GPU är den programvarubaserade grafikrenderaren."),
    "Track %.2d (%s) - Start %.2d:%.2d:%.2d, Length %.2d:%.2d:%.2d\n": (
        "Spår %.2d (%s) – start %.2d:%.2d:%.2d, längd %.2d:%.2d:%.2d\n",
        "Bevarar alla tidsplatshållare och radslutet; gör etiketten naturlig på svenska."),
    "Reset settings...": ("Återställ inställningarna…", "Bestämd form passar kommandot för återställning."),
    "Pad": ("Handkontroll", "Pad avser den emulerade spelkontrollen."),
    "PCSX-Redux can automatically update itself.\n\nIf you enable the auto update option, it will check for new updates\non startup. No personal data nor identifiable token is sent for this\nprocess. The update server is run by the PCSX-Redux project behind\nCloudflare, which can see your IP address like any CDN.\n\nIf an update is available, you will get prompted to download and\ninstall it. You can still download versions of PCSX-Redux as usual\nfrom its website.\n\nIf you want to change this setting later, you can go to the\nConfiguration -> System menu.": (
        "PCSX-Redux kan uppdateras automatiskt.\n\nOm du aktiverar automatisk uppdatering söker programmet efter\nuppdateringar vid start. Inga personuppgifter eller token som kan\nkopplas till dig skickas. Uppdateringsservern drivs av PCSX-Redux-projektet\nbakom Cloudflare, som kan se din IP-adress precis som andra CDN-tjänster.\n\nOm en uppdatering finns tillgänglig får du frågan om du vill hämta och\ninstallera den. Du kan fortfarande hämta versioner av PCSX-Redux som vanligt\nfrån webbplatsen.\n\nDu kan ändra inställningen senare via menyn\nKonfiguration -> System.",
        "Förbättrar flyt och begriplighet; behåller informationsinnehåll, menyväg och styckeindelning."),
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
previous_review = D / "batch-019-reviewed.json"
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

(D / "batch-019-reviewed.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
(D / "batch-019-readback.json").write_text(json.dumps({
    "project": "pcsx-redux",
    "resource_id": rows[0]["translation_id"].split(":s:")[0],
    "language": "l:sv",
    "reviewed_rows": len(rows),
    "updated_rows": len(changed),
    "verified_rows": len(readback),
    "rows": readback,
}, ensure_ascii=False, indent=2) + "\n")
(D / "batch-019-targets.txt").write_text("\n".join(row["target_new"] for row in rows) + "\n")
(D / "batch-019-plain.txt").write_text("\n".join(row["target_new"] for row in rows) + "\n")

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
(D / "batch-019-reviewed.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
(D / "batch-019-reviewed.sv.po").write_text(po)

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

(D / "batch-019-summary.json").write_text(json.dumps({
    "project": "PCSX Redux",
    "resource": "i18n/pcsx-redux.pot (main)",
    "batch": 19,
    "reviewed_this_batch": len(rows),
    "updated_this_batch": len(changed),
    "verified_by_api": len(readback),
    "reviewed_flag_set": False,
    "proofread_flag_set": False,
    "previous_total_reviewed": 915,
    "total_reviewed": 915 + len(rows),
    "source_total": 1266,
    "remaining_unreviewed": 1266 - 915 - len(rows),
    "format_checks": "pending",
    "qa_pending": True,
}, ensure_ascii=False, indent=2) + "\n")
print(f"REVIEWED={len(rows)} UPDATED={len(changed)} API_READBACK={len(readback)}")
