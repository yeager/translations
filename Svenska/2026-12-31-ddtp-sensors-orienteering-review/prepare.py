import json
import textwrap
from pathlib import Path
from ddtp_send_parallel import validate
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage
from ddtp_surface_language import issues

root = Path(__file__).resolve().parent
reviews = {'python3-sensorpro-ble': ('Bibliotek för kommunikation med SensorPro BLE-enheter', 'Biblioteket möjliggör kommunikation med SensorPro-enheter via Bluetooth Low Energy (BLE), bland annat för datainsamling och enhetskonfiguration. Det stöder automatisk identifiering av anslutna SensorPro-enheter och integrering med system för hemautomation. Det underlättar övervakning och hantering i realtid och ger användare effektiva möjligheter att styra enheterna och samla in data från dem.'), 'python3-sensorpush-ble': ('Tolkning av data från SensorPush BLE-enheter', 'Biblioteket kommunicerar med SensorPush-enheter via Bluetooth Low Energy (BLE). Det hämtar sensordata som temperatur, luftfuktighet och lufttryck från SensorPush-enheter som stöds. Biblioteket identifierar automatiskt enheter och bearbetar mottagna data så att de kan användas vidare. Det stöder flera SensorPush-modeller, däribland HT1, HT.w och HTP.xw.'), 'python3-rapt-ble': ('Tolkning av BLE-paket från RAPT Pill-hydrometrar', 'Biblioteket tolkar Bluetooth Low Energy-paket (BLE) från RAPT Pill-hydrometrar. Det samlar in och tolkar telemetridata och förenklar integrering med andra program som använder dessa data. Det används främst för övervakning och datainsamling i realtid från RAPT Pill-hydrometrar, bland annat för att hämta uppgifter om relativ densitet och temperatur.'), 'python3-regenmaschine': ('Bibliotek för styrning av RainMachines smarta Wi-Fi-bevattningsstyrenheter', 'Biblioteket ger ett gränssnitt för att hantera RainMachines smarta Wi-Fi-bevattningsstyrenheter via ett lokalt nätverk (LAN) eller på distans via RainMachine-molnet. Användare kan styra bevattningen, övervaka zoner, hantera program och hämta diagnostisk information. Funktionerna omfattar att starta och stoppa bevattning i zoner, aktivera och inaktivera program, justera körtider och hantera indata med väderinformation.'), 'python3-sireader': ('Python-modul för kommunikation med SportIdent-huvudstationer (Python 3)', 'Sireader är en Python-modul för kommunikation med en SportIdent-huvudstation för avläsning av SportIdent-kort. SportIdent är ett elektroniskt stämplingssystem som främst används vid orienteringstävlingar.\n\nSireader stöder två huvudsakliga driftlägen. Det kan användas för fullständig kortavläsning eller i kontrollstationsläge för att skicka stämplingar från en kontroll. Det första läget används vanligtvis för att läsa av kort efter målgång och föra över kortdata till ett tävlingsprogram. Det andra används för att få liveresultat från en mellankontroll.\n\nDet här paketet innehåller Python 3.x-versionen av biblioteket.')}
source = json.loads((root.parent / "DDTP-review-workbench-local-072.json").read_text())
rows = []
for name, (short, long) in reviews.items():
    meta = next(r for r in source if r["package"] == name)
    assert sha(meta["original_short"], meta["original_long"]) == meta["source_sha256"]
    row = {k: meta[k] for k in ("package", "description_id", "description_md5", "popcon_rank", "original_short", "original_long", "source_sha256")}
    row.update(candidate_short=short, candidate_long=(chr(10)+" ."+chr(10)).join(textwrap.fill(p, 79, initial_indent=" ", subsequent_indent=" ", break_long_words=False, break_on_hyphens=False) for p in long.split(chr(10)*2)), language_checked=True, live_source_checked=True, second_pass_checked=False, approved=False, submitted=False)
    validate(row)
    print(name, "structure", structure_issues(row["original_long"], row["candidate_long"]), "triage", triage(row)["issues"], "surface", issues(row))
    rows.append(row)
(root / "draft.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
