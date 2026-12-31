import json
import textwrap
from pathlib import Path
from ddtp_send_parallel import validate
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage
from ddtp_surface_language import issues

root = Path(__file__).resolve().parent
reviews = {'python3-slidge-sphinx-extensions': ('Sphinx-tillägg för dokumentation av slidge-moduler', 'Det här paketet används endast för att bygga dokumentationen för slidge.'), 'python3-smart-meter-texas': ('Hämta data från Smart Meter Texas inofficiella API', 'Biblioteket möjliggör asynkron anslutning till Smart Meter Texas inofficiella API med aiohttp. Det kan hämta instrumentpanelen och den aktuella mätaravläsningen. Flera andra API-slutpunkter har ännu inte implementerats.'), 'python3-songpal': ('Styr Sony-enheter med Songpal-protokollet', 'Biblioteket styr Sony-enheter som stöder Songpal, till exempel soundbarer, AV-receivrar och trådlösa högtalare. Kommunikationen sker via Songpal-protokollet och möjliggör bland annat strömstyrning, volymjustering, ljudinställningar och val av ingång. Biblioteket kommunicerar med enheterna via Wi-Fi så att flera inställningar och funktioner kan hanteras direkt. Bland modellerna som stöds finns olika soundbarer och receivrar för Sonys ljudprodukter. Biblioteket innehåller också kommandoradsverktyg för enklare användning.'), 'python3-stookalert': ('Python-paket för frågor till RIVM:s Stookalert API', 'Biblioteket kommunicerar med RIVM:s Stookalert API för att hämta uppgifter om ogynnsamma väderförhållanden eller dålig luftkvalitet. Syftet är främst att informera användare när RIVM utfärdar en stookalert med en uppmaning att avstå från vedeldning för att förebygga möjliga hälsoproblem i området. Uppgifterna kan integreras i olika program för att övervaka och reagera på varningar om luftkvaliteten.'), 'python3-stookwijzer': ('Bibliotek för frågor till Stookwijzers och Luchtmeetnets API:er', 'Biblioteket kan hämta uppgifter om vindhastighet och luftkvalitetsindex från Stookwijzers och Luchtmeetnets API:er. Genom att analysera dessa miljövärden ger det råd om huruvida man bör elda pallar eller ved eller använda en grill. Det bidrar till att minska hälsorisker förknippade med dålig luftkvalitet och höga vindhastigheter. Uppgifterna kommer från Atlas Leefomgeving för att informationen ska vara korrekt och aktuell.'), 'python3-siobrultech-protocols': ('Bibliotek för avkodning av Brultech-enheters protokoll', 'Biblioteket stöder avkodning av paketformat från enheter från Brultech Research, däribland GEM- och ECM-mätare. Enligt Sans-I/O-principen hanterar användaren själv dataöverföringen mellan nätverksgränssnitten och biblioteket. Det gör det möjligt att integrera biblioteket med olika I/O- och samtidighetsbibliotek och använda både synkrona och asynkrona ramverk. En grundläggande uppsättning API-anrop för kommunikation med enheterna stöder konfiguration och datahämtning, till exempel justering av paketformat och synkronisering av enhetsklockor. En mekanism gör det också möjligt att utföra egna API-anrop utöver de inbyggda. När flera enheter delar anslutning kan enhetsspecifika API-kommandon skickas med deras unika identifierare.')}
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
