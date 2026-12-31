import json
import textwrap
from pathlib import Path
from ddtp_send_parallel import validate
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage
from ddtp_surface_language import issues

root = Path(__file__).resolve().parent
reviews = {
    "python3-pysuez": (
        "Bibliotek för att hämta vattenförbrukningsdata från ett Suez-konto",
        "Biblioteket hämtar vattenförbrukningsdata från användarens Suez-konto på webbplatsen Tout Sur Mon Eau. Det ger tillgång till daglig förbrukning för innevarande och föregående månad, månadsförbrukning för de senaste 26 månaderna, den högsta månadsförbrukningen och total förbrukning för innevarande och tidigare år. Vattenmätarens ID finns på användarkontot och behövs för att hämta uppgifterna."
    ),
    "python3-pyswitchbee": (
        "Styr SwitchBee-enheter för smarta hem via ett lokalt nätverk",
        "Biblioteket kommunicerar med SwitchBee-enheter för smarta hem via ett lokalt nätverk. Det hanterar enheter som strömbrytare, jalusier, lampor och termostater. Användare kan bland annat justera dimmern, ändra jalusiernas läge och hantera tidsstyrda strömbrytare."
    ),
    "python3-python-mystrom": (
        "Asynkron Python-klient för myStrom-enheter",
        "Detta är en asynkron Python-klient för myStroms API som kommunicerar med enheter som lampor, smartpluggar och knappar. Klienten stöder grundfunktionerna i myStroms API, däribland övervakning av elförbrukning, styrning av reläer och hantering av enhetskonfigurationer. Användare kan kommunicera programmatiskt med nätverksanslutna myStrom-enheter via HTTP-förfrågningar. Funktionerna omfattar att hämta status, övervaka elförbrukning, styra smartpluggarnas reläer, hantera lampornas färg och tillstånd samt konfigurera knappar."
    ),
    "python3-python-otbr-api": (
        "Python-gränssnitt till en OpenThread Border Router (OTBR) via REST-API:t",
        "Python-gränssnitt för kommunikation med en OpenThread Border Router (OTBR) via dess REST-API. Det underlättar hantering och övervakning av nätverksegenskaper och konfigurationer. Det stöder bland annat att ange och hämta aktiva och väntande datamängder samt hantera enheters tillstånd."
    ),
    "python3-pytibber": (
        "Bibliotek för att hämta eldata från Tibber",
        "Biblioteket kommunicerar med Tibber och hämtar uppgifter om elpriser och elförbrukning. Det stöder uppföljning av förbrukningen i realtid om användaren har en Tibber Pulse- eller Watty-enhet. Anslutningen till Tibbers API ger tillgång till detaljerad energistatistik och analys. Genom att automatisera kommunikationen med Tibbers plattform underlättar gränssnittet övervakning och hantering av energianvändningen."
    ),
}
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
