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
    "python3-pynuki": (
        "Bibliotek för kommunikation med Nuki-lås och dörröppnare",
        "Biblioteket kommunicerar med Nuki Smart Locks och Nuki Openers via en Nuki Bridge. Det kan låsa och låsa upp dörrar samt hantera dörröppnarnas öppningsläge. Användare kan aktivera eller inaktivera Continuous Mode för Nuki Openers, vilket automatiskt öppnar dörren när porttelefonens summer ljuder. Biblioteket kan också hantera händelser från Nuki-enheter, till exempel när det ringer på dörren. Integrationen med Nuki Bridges HTTP-API gör det möjligt att styra smartlåsen och dörröppnarna och hämta deras status."
    ),
    "python3-pyotgw": (
        "Bibliotek för kommunikation med OpenTherm Gateway",
        "Biblioteket ger ett gränssnitt till OpenTherm Gateway via seriella anslutningar eller nätverksanslutningar. Det kommunicerar med värmepannor och termostater för att skicka och ta emot kommandon och statusuppdateringar. Funktionerna omfattar att ange börvärden, hantera tillfälliga inställningar för varmvatten och konfigurera GPIO-stift. Det går att hämta utförlig statusinformation från anslutna enheter och välja specifika mätvärden, till exempel temperaturer, tryck och driftstatus. Biblioteket stöder både läsning och skrivning för att styra anslutna värmesystem."
    ),
    "python3-pypjlink2": (
        "Implementering av PJLink-protokollet klass 1 för projektorstyrning",
        "Biblioteket gör det möjligt att styra projektorer som stöder PJLink-protokollet. Via ett standardiserat gränssnitt kan användare styra strömmen, välja ingång och använda andra projektorfunktioner. Biblioteket har särskilt stöd för att styra Optoma-projektorer. Genom nätverkskommunikation kan projektorstyrningen integreras i större automationssystem för central hantering och övervakning."
    ),
    "python3-pyplaato": (
        "Asynkron klient för att hämta sensordata från Plaato Airlock och Keg",
        "Biblioteket ger ett gränssnitt för att hämta data från Plaato Airlock- och Keg-enheter via deras officiella API. Det är särskilt avsett för ölbryggare och hämtar bland annat uppgifter om ölnivå, tappningsstatus och temperatur från Keg. För Airlock hämtar det mätvärden som antal bubblor, CO2-volym och flera jäsningsparametrar. Biblioteket kommunicerar med Plaato-sensorer via internet och kräver en autentiseringstoken för åtkomst till data. Det gör det möjligt att övervaka jäsning och lagringsförhållanden med anslutna Plaato-enheter och följa bryggningens utveckling. Implementeringen är oberoende och är varken knuten till eller stödd av Plaato."
    ),
    "python3-pysensibo": (
        "Bibliotek för kommunikation med Sensibos luftkonditioneringsregulatorer",
        "Biblioteket kommunicerar med Sensibos luftkonditioneringsregulatorer via deras moln-API. Användare kan läsa och styra bland annat temperatur- och fuktighetsinställningar, fläkthastigheter och pendellägen. Det stöder också aktivering och konfigurering av funktioner som Climate React och Pure Boost för klimatanpassning utifrån omgivningens förhållanden. Användare kan dessutom hantera timerinställningar och hämta diagnostisk information om enheterna, inklusive sensorvärden för luftkvalitet och indikatorer för systemstatus. Detta är särskilt användbart när Sensibo-enheter integreras med automationsplattformar för att skapa anpassningsbar klimatstyrning."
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
