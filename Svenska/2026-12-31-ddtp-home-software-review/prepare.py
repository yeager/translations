import json
import textwrap
from pathlib import Path
from ddtp_send_parallel import validate
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage
from ddtp_surface_language import issues

root = Path(__file__).resolve().parent
reviews = {'python3-robotraconteur': ('Python-modul för Robot Raconteur', 'Robot Raconteur är ett kommunikationsramverk för robotteknik och automation. Det här paketet tillhandahåller Python-modulen för Robot Raconteur.'), 'python3-romy': ('Bibliotek för styrning av ROMY-dammsugare med Wi-Fi', 'Biblioteket kommunicerar med ROMY-dammsugare som har Wi-Fi. Det stöder funktioner för att starta, pausa, fortsätta och stoppa städningen samt skicka tillbaka dammsugaren till basen. Biblioteket kan också ge sensorvärden som batterinivå och Wi-Fi-signalstyrka samt städstatistik som total städtid, antal körningar och städad yta. För modeller som stöds kan det dessutom upptäcka om dammbehållare och vattentankar finns på plats och mäta smutsnivån i dammbehållaren. Biblioteket använder ROMY-enheternas lokala gränssnittsprotokoll och kräver ett lösenord som finns under dammbehållaren.'), 'python3-roonapi': ('Bibliotek för kommunikation med Roons API', 'Biblioteket ger ett gränssnitt till Roons API för kommunikation med Roon-servrar, bland annat för att hantera musikuppspelning. Användare kan ansluta till sin Roon-server, prenumerera på uppdateringar och styra olika Roon-zoner och enheter. Biblioteket hanterar kommunikationen med servern och ger detaljerad kontroll över funktionerna för musikhantering i Roon.'), 'python3-rova': ('Python-gränssnitt för åtkomst till ROVA:s avfallskalender', 'ROVA är en avfallshanteringstjänst i Nederländerna som arbetar för rena och hållbara boendemiljöer. Detta Python-bibliotek ger program åtkomst till ROVA:s scheman för avfallshämtning via tjänstens inofficiella API. \n\nAnvändare kan hämta datum för avfallshämtning genom att ange postnummer och husnummer, vilket gör det lättare att hålla reda på hämtningsschemat.'), 'python3-rpi-bad-power': ('Upptäck problem med strömförsörjningen på Raspberry Pi', 'Biblioteket upptäcker problem med strömförsörjningen på en Raspberry Pi. Det övervakar systemet för underspänning och hjälper användare att identifiera problem med strömförsörjningen. Biblioteket läser systemposter för att avgöra om enheten har underspänning, så att användaren kan vidta åtgärder för att säkerställa en stabil strömförsörjning. Det stöder kärnversion 4.14 och senare och ger ett enkelt sätt att kontrollera strömförsörjningens tillförlitlighet.')}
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
