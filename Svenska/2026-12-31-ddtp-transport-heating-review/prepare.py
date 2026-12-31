import json
import textwrap
from pathlib import Path
from ddtp_send_parallel import validate
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage
from ddtp_surface_language import issues

root = Path(__file__).resolve().parent
reviews = {'python3-uiprotect': ('Inofficiellt Python-API och CLI för UniFi Protect', 'uiprotect är ett inofficiellt API för UniFi Protect. Modulen kommunicerar med övervakningsprogramvaran UniFi Protect som är installerad på en UniFi OS-konsol, till exempel Ubiquiti CloudKey+ eller UniFi Dream Machine Pro.'), 'python3-vehicle': ('Asynkron klient för att hämta fordonsinformation från RDW', 'Biblioteket kommunicerar med RDW, Nederländernas fordonsmyndighet, för att hämta detaljerad information om fordon med hjälp av deras registreringsnummer. Det ger tillgång till öppna data från RDW, bland annat uppgifter om fordonsregistrering, tillstånd och besiktning. Uppgifterna kan vara användbara för att följa viktig fordonsinformation, till exempel datum för nästa besiktning och andra viktiga egenskaper. Biblioteket använder asynkron programmering för effektiv datahantering och är utformat för att enkelt kunna integreras med andra system.'), 'python3-wiffi': ('Bibliotek för kommunikation med STALL WIFFI-enheter', 'Biblioteket ger ett gränssnitt till enheter från STALL WIFFI, till exempel Weatherman och Rainyman. Det gör att Home Assistant kan ansluta direkt till enheterna genom att öppna en TCP-serversocket som lyssnar efter inkommande JSON-telegram. Biblioteket hanterar kommunikationen med WIFFI-enheterna, inklusive att ta emot data och omvandla dem till läsbara mätvärden.'), 'python3-wolf-comm': ('Bibliotek för kommunikation med Wolf SmartSet Cloud', 'Biblioteket kommunicerar med Wolf SmartSet Cloud och kan hämta värmesystemets statusuppgifter, till exempel temperatur, tryck och värmeläge. Det stöder skapande av sessioner och har inbyggd autentisering för säker åtkomst till data. Användare kan samla in detaljerad information om sina enheter och parametrar för att bättre förstå och styra värmesystemen. Biblioteket kan hantera parametrar genom att ta bort dubbletter, vilket ger tillförlitliga och koncisa data för vidare bearbetning.'), 'python3-wsdot': ('Python-gränssnitt till API:erna på wsdot.wa.gov', 'Detta är ett inofficiellt Python-gränssnitt till API:et för Washington State Department of Transportation (WSDOT). Det ger enkel tillgång till trafikinformation i realtid, till exempel vägförhållanden, trafikflöde, kamerabilder och restider. Genom att tillhandahålla ett gränssnitt till REST-API:t förenklar det dataförfrågningar och tolkning av svaren. En API-nyckel från WSDOT krävs för att använda paketet.')}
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
