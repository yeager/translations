import json
import textwrap
from pathlib import Path
from ddtp_send_parallel import validate
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage
from ddtp_surface_language import issues

root = Path(__file__).resolve().parent
reviews = {'python3-pyvolumio': ('Bibliotek för styrning av mediaspelaren Volumio', 'Biblioteket ger ett programmerbart gränssnitt till mediaspelaren Volumio. Användare kan hämta systeminformation och styra uppspelningen med funktioner som spela upp, pausa och stoppa. Det går också att justera volymen och hämta spelarens aktuella tillstånd. Biblioteket kommunicerar med Volumio-instanser via nätverket och möjliggör fjärrstyrning över ett lokalt nätverk med enkla kommandon.'), 'python3-pyws66i': ('Python-gränssnitt för styrning av Soundavo WS66i-förstärkare med 6 zoner', 'Biblioteket ansluter till och styr Soundavo WS66i-förstärkaren med 6 zoner via ett nätverk. Användare kan hantera ljudinställningar och driftlägen för förstärkarens zoner via telnet-protokollet. Det går att hämta och ange zonernas status och inställningar för bland annat ström, ljudavstängning, volym, diskant, bas, balans och källa. Nätverksanslutningen gör det möjligt att hantera ljudfördelningen mellan flera zoner. Biblioteket stöder även avancerad styrning av zonspecifika funktioner, däribland lägena Do Not Disturb och Public Announcement, för mer omfattande ljudkonfigurationer.'), 'python3-pyxiaomigateway': ('Bibliotek för kommunikation med Xiaomi Gateway', 'Biblioteket tillhandahåller verktyg för att kommunicera med Xiaomi Gateway och integrera olika Xiaomi-enheter som är kompatibla med Aqara. Det stöder bland annat styrning av gatewayens belysning samt hantering av enhetsanslutningar och sensordata. Kommunikationen med Xiaomi Gateway underlättar lokal pushintegrering för flera smarta enheter i hemnätverket. Biblioteket hanterar kommunikation baserad på MAC-adresser och parkoppling av enheter för att ansluta kompatibla enheter som sensorer, strömbrytare och larm via Wi-Fi. Det går också att styra ringsignaler för att anpassa hemautomationen.'), 'python3-pyyardian': ('Python-modul för styrning av Yardians bevattningssystem', 'PyYardian möjliggör direkt kommunikation med Yardian-enheter via deras IP-adresser. Modulen förenklar integrering och automatisering av Yardian-styrenheter i system för hemautomation eller egna program. Den gör det möjligt att hantera bevattningsscheman, övervaka systemstatus och köra kommandon på distans.'), 'python3-qingping-ble': ('Bibliotek för kommunikation med Qingping BLE-enheter', 'Biblioteket tillhandahåller verktyg för kommunikation och datahämtning från olika Qingping-enheter med Bluetooth Low Energy (BLE). Det stöder bland annat luftkvalitetsmätare, väckarklockor, dörr- och fönstersensorer, termo-hygrometrar, rörelse- och ljussensorer samt CO2-mätare. Det underlättar integrering av enheterna i andra system genom att möjliggöra datahämtning och övervakning via BLE.')}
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
