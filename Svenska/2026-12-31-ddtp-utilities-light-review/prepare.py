import json
import textwrap
from pathlib import Path
from ddtp_send_parallel import validate
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage
from ddtp_surface_language import issues

root = Path(__file__).resolve().parent
reviews = {'python3-toonapi': ('Asynkron Python-klient för Quby ToonAPI', 'Detta asynkrona Python-bibliotek ger ett gränssnitt till Quby ToonAPI för kommunikation med Quby-termostater. Termostaterna säljs även under namnen Eneco Toon, Engie Electrabel Boxx och Viesgo. Biblioteket kan styra och övervaka termostaterna via den gemensamma API-slutpunkten. Det stöder bland annat hämtning och aktivering av avtal samt uppdatering av termostatstatus. Biblioteket är optimerat för integrering med system för hemautomation som Home Assistant.'), 'python3-ttls': ('Asynkrona förfrågningar till Twinkly LED-enheter', 'Biblioteket möjliggör asynkron kommunikation med Twinklys LED-ljusslingor. Användare kan skicka kommandon till sina Twinkly-enheter, hantera effekter och styra belysningsinställningar. Via asynkrona förfrågningar kan de växla mellan statiska färger och effekter samt slå på och stänga av belysningen. Biblioteket stöder också skapande av ljussekvenser som kan läsas in och sekvenser i realtid för olika belysningsuppsättningar och visningar.'), 'python3-twentemilieu': ('Asynkron klient för Twente Milieus API för avfallshämtning', 'Biblioteket tillhandahåller en asynkron klient för Twente Milieus API för avfallshämtning. Program kan fråga efter hämtningsdagar för olika typer av avfall, såsom plast, organiskt avfall, papper, icke återvinningsbart avfall och julgranar. Biblioteket kommunicerar med Twente Milieus system för att hämta och leverera exakta hämtningsscheman för specifika adresser. Det är särskilt användbart för automatiserade aviseringar och integrationer med andra tjänster som behöver aktuella uppgifter om avfallshämtning.'), 'python3-ultraheat-api': ('Läs förbrukningsdata från Landis & Gyr Ultraheat-värmemätare', 'Biblioteket kan läsa förbrukningsdata från Landis & Gyr Ultraheat-värmemätare via ett optiskt gränssnitt. Det kan hämta detaljerad information om värmeförbrukning, volymförbrukning, enhetsnummer, felkoder, drifttimmar och andra mätvärden. Biblioteket kommunicerar med värmemätaren via en IR-läsare (USB) som måste anslutas till datorn som kör skriptet. Det kan hämta data i flera energi- och volymenheter och hantera elförbrukning för analys och diagnostik av värmemätning.')}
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
