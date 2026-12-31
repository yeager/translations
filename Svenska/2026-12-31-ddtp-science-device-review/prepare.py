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
    "python3-pysmarlaapi": (
        "Bibliotek för styrning av Swing2Sleep Smarla via Wi-Fi",
        ["Biblioteket ger ett gränssnitt för att hantera Swing2Sleep Smarla-enheter. Användare kan ansluta till och styra enheten via en nätverksanslutning. Smarla-enheten måste ha fast programvara av version 1.6.X eller senare. Från en nätverksmiljö som stöds kan användare starta, stoppa och konfigurera Swing2Sleep Smarla."]
    ),
    "python3-pysmartapp": (
        "Bibliotek för att skapa SmartThings SmartApps med asyncio",
        ["Biblioteket gör det möjligt att bygga SmartThings SmartApps som använder asyncio för händelsestyrd programmering. Det tillhandahåller verktyg för att ta emot och hantera händelser under SmartApp-appens livscykel via webhooks, vilket underlättar integrering av SmartThings-kompatibla enheter i olika system. Biblioteket kommunicerar med SmartThings Cloud API för att hantera enheter som lampor, lås, termostater och sensorer. Användare kan registrera återanropsfunktioner för specifika livscykelhändelser för att styra och övervaka sina SmartThings-miljöer."]
    ),
    "python3-pysmlight": (
        "Python-bibliotek för styrning av SMLIGHT SLZB-06-koordinatorer",
        ["PySMLIGHT ger ett asynkront gränssnitt till HTTP-API:t som exponeras av SMLIGHT SLZB-06 och liknande nätverkskoordinatorer. Dessa enheter gör Zigbee- eller Thread-radioenheter tillgängliga via Ethernet, Wi-Fi eller USB för programvara för hemautomation som ZHA och Zigbee2MQTT. Varianter med en radio, flera radioenheter och nyare enheter i U-serien stöds.",
         "Biblioteket hanterar autentisering och ger tillgång till information om enheter, sensorer, radioenheter och fast programvara. Det kan ändra inställningar, söka efter trådlösa nätverk, starta uppdateringar av den fasta programvaran, starta om enheten eller dess radioenheter och växla en radioenhet till starthanterar- eller routerläge. Det stöder också statusmeddelanden som skickas från servern, BLE-proxydatagram och kringutrustning som summer, infraröda sändtagare och omgivningsbelysning där sådan finns."]
    ),
    "python3-pyspike": (
        "Python 3-bibliotek för numerisk analys av likhet mellan spiktåg",
        ["PySpike är ett Python-bibliotek för numerisk analys av likhet mellan spiktåg. Kärnfunktionerna implementerar ISI-avstånd, SPIKE-avstånd och SPIKE-synkronisering. Biblioteket har funktioner för att beräkna multivariata profiler och avståndsmatriser samt för att beräkna medelvärden och bearbeta spiktåg."]
    ),
    "python3-pysqm": (
        "Programvara för avläsning och plottning av SQM-data",
        ["PySQM är en plattformsoberoende programvara med öppen källkod som läser och plottar data från fotometrarna Unihedron SQM-LE och SQM-LU. Den skriver ut filer i formatet International Dark Sky Association (IDA) NSBM Community Standards for Reporting Skyglow Observations (http://www.darksky.org/night-sky-conservation/248)."]
    ),
    "python3-pystiebeleltron": (
        "Python-API för Stiebel Eltron ISG-webbgateway via Modbus",
        ["Biblioteket ger ett Python-gränssnitt för kommunikation med Stiebel Eltron ISG-webbgateway via Modbus-protokollet. Det underlättar övervakning och styrning av integrerade ventilationsenheter och värmepumpar från Stiebel Eltron. Via Modbus kan användare komma åt olika funktioner hos Stiebel Eltrons enheter, till exempel justera inställningar för värme och ventilation. Kommunikationen sker via en nätverksanslutning till ISG WEB och gör det möjligt att hämta temperaturinställningar eller uppdatera enhetskonfigurationer. Biblioteket är utformat för bland annat LWZ504e och LWZ304 och ger anslutnings- och hanteringsfunktioner för hårdvara från Stiebel Eltron som stöds via sitt strukturerade API."]
    ),
}
source = json.loads((root.parent / "DDTP-review-workbench-local-072.json").read_text())
rows = []
for name, (short, paras) in reviews.items():
    meta = next(r for r in source if r["package"] == name)
    assert sha(meta["original_short"], meta["original_long"]) == meta["source_sha256"]
    row = {k: meta[k] for k in ("package", "description_id", "description_md5", "popcon_rank", "original_short", "original_long", "source_sha256")}
    blocks = [textwrap.fill(p, 79, initial_indent=" ", subsequent_indent=" ", break_long_words=False, break_on_hyphens=False) for p in paras]
    row.update(candidate_short=short, candidate_long="\n .\n".join(blocks), language_checked=True, live_source_checked=True, second_pass_checked=False, approved=False, submitted=False)
    validate(row)
    print(name, "structure", structure_issues(row["original_long"], row["candidate_long"]), "triage", triage(row)["issues"], "surface", issues(row))
    rows.append(row)
(root / "draft.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
