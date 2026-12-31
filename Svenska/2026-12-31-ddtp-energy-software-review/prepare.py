import json
import textwrap
from pathlib import Path
from ddtp_send_parallel import validate
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage
from ddtp_surface_language import issues

root = Path(__file__).resolve().parent
reviews = {'python3-sluurp': ('Starta skalskript med Slurms SBATCH-kommando', 'sluurp är ett Python-paket som tillhandahåller ett API för att starta skalskript med Slurms SBATCH-kommando.'), 'python3-sunweg': ('Bibliotek för att hämta data från sunweg.net', 'Biblioteket låter användare samla in och hantera information från WEG:s solcellsväxelriktare via plattformen Sun WEG. Det loggar in på Sun WEG-kontot för att komma åt data från specifika anläggningar och växelriktare och skapar sensorer för att följa deras prestanda. Genom att samla in uppgifter om varje växelriktare och dess komponenter hjälper biblioteket till att övervaka solelproduktionen och säkerställa att systemet fungerar optimalt.'), 'python3-taskchampion-py': ('Python-bindningar för TaskChampion', 'Paketet innehåller Python-bindningar för TaskChampion. Bindningarna följer TaskChampions API nära, med minimal anpassning för Python.'), 'python3-technove': ('Asynkron klient för TechnoVE Smart Charging Stations API', 'Biblioteket ger ett asynkront gränssnitt till det lokala API:t för TechnoVE Smart Charging Stations. Det kan hämta data i realtid, till exempel in- och utspänning, ström, total energiförbrukning, Wi-Fi-signalstyrka och stationens olika statusuppgifter. Användare kan också styra funktioner som automatiskt laddningsläge, vilket gör det möjligt att starta laddningen automatiskt eller manuellt när ett fordon ansluts.'), 'python3-thermopro-ble': ('Bibliotek för kommunikation med ThermoPro BLE-sensorer', 'Biblioteket kommunicerar med ThermoPro-sensorer via Bluetooth Low Energy (BLE). Det stöder olika modeller av ThermoPro-enheter och gör det möjligt att hämta data från dem. Biblioteket kan automatiskt identifiera enheter som stöds via Bluetooth, vilket underlättar integrering av ThermoPro-sensorer i olika program. Det gör det möjligt att läsa av temperatur och luftfuktighet för noggrann miljöövervakning.'), 'python3-simplehound': ('Bibliotek för kommunikation med Sighthound Cloud API', 'Biblioteket ger ett gränssnitt till Sighthound Cloud API för att upptäcka människor, ansikten och registreringsskyltar i bilder. Användare kan bearbeta bilder via Sighthound-tjänsten och hämta detaljerade detektionsresultat. Det går att hantera bilduppladdningar och bearbeta resultaten, som innehåller information om de upptäckta objektens avgränsningar och klassificering, till exempel personer och fordon. Biblioteket kommunicerar också med Sighthounds molntjänst för att spåra och rapportera detektionshändelser effektivt.')}
source = json.loads((root.parent / "DDTP-review-workbench-local-072.json").read_text())
rows = []
for name, (short, long) in reviews.items():
    meta = next(r for r in source if r["package"] == name)
    assert sha(meta["original_short"], meta["original_long"]) == meta["source_sha256"]
    row = {k: meta[k] for k in ("package", "description_id", "description_md5", "popcon_rank", "original_short", "original_long", "source_sha256")}
    row.update(candidate_short=short, candidate_long=textwrap.fill(long, 79, initial_indent=" ", subsequent_indent=" ", break_long_words=False, break_on_hyphens=False), language_checked=True, live_source_checked=True, second_pass_checked=False, approved=False, submitted=False)
    validate(row)
    print(name, "structure", structure_issues(row["original_long"], row["candidate_long"]), "triage", triage(row)["issues"], "surface", issues(row))
    rows.append(row)
(root / "draft.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
