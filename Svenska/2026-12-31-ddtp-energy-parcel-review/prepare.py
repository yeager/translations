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
    "python3-pyseventeentrack": (
        "Spåra paket med 17track.net",
        "Biblioteket ger ett gränssnitt till 17track.net för paketspårning. Användare kan logga in på sina 17track.net-konton, hämta en sammanfattning av paketens status och få detaljerad information om varje paket, till exempel aktuell plats, status och tillhörande tidsstämplar och händelser. Biblioteket använder ett inofficiellt API som gör att användare kan hantera paketspårningen direkt i sitt program. Det går att lägga till nya paket med hjälp av deras spårningsnummer och hämta tillhörande uppgifter, såsom destinations- och ursprungsländer, visningsnamn och annat."
    ),
    "python3-pysma": (
        "Bibliotek för kommunikation med en SMA Solar WebConnect-modul",
        "Biblioteket kommunicerar med SMA Solar WebConnect-moduler för att hämta data från solväxelriktare, energimätare och batteriväxelriktare. Det ansluter till WebConnect-gränssnittet på SMA-enheter och hämtar mätvärden som elproduktion, spänning, ström och nätfrekvens. Med detaljerad sensorinformation stöder biblioteket övervakning och analys av solenergiproduktion och förbrukning."
    ),
    "python3-pysmappee": (
        "Bibliotek för åtkomst till Smappees enheter för energiövervakning",
        "Biblioteket ger ett gränssnitt för att ansluta till Smappees energimätare och tillhörande enheter, såsom Smappee Comfort Plugs och Switches. Det underlättar kommunikationen mellan Smappee-enheter och klientprogram via ett utvecklings-API och ett MQTT-gränssnitt. Biblioteket stöder olika typer av Smappee-mätare, däribland Energy, Solar, Plus, Pro och Genius. Användare kan hämta uppgifter om energiförbrukning, solenergiproduktion och enheternas status samt styra enskilda enheter på distans. Biblioteket kommunicerar med Smappees moln-API för bredare åtkomst och använder lokal MQTT för vissa enhetskonfigurationer. Det ger flexibilitet vid datainhämtning och enhetshantering i ett nätverk."
    ),
    "python3-pypoint": (
        "API för Minut Point",
        "Biblioteket integrerar Minut Point och möjliggör kommunikation med dess molntjänster. Det gör det möjligt att övervaka olika sensorvärden och utföra åtgärder som att aktivera eller avaktivera hemlarmet. Biblioteket kommunicerar med Minuts moln för att ge uppdateringar av sensordata i realtid, inklusive temperatur, luftfuktighet, rörelsedetektering och ljudnivåer."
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
