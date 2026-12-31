import json
import textwrap
from pathlib import Path
from ddtp_send_parallel import validate
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage
from ddtp_surface_language import issues

root = Path(__file__).resolve().parent
reviews = {'python3-pyuvm': ('Python-implementering av UVM med cocotb', ['pyuvm är en implementation av Universal Verification Methodology (UVM) i Python i stället för SystemVerilog. pyuvm använder cocotb för att kommunicera med simulatorn och schemalägga simuleringshändelser.', 'pyuvm implementerar de vanligaste delarna av UVM och drar nytta av att Python saknar strikt typning och inte kräver parametriserade klasser. Projektet omstrukturerar delar av UVM som blev alltför komplicerade på grund av typning eller äldre kod.']), 'python3-pyvicare': ('Bibliotek för åtkomst till Viessmanns värmeutrustning via ViCare API', ['Biblioteket ger åtkomst till Viessmanns värmeutrustning via det officiella ViCare API. Användare kan styra olika funktioner hos nätverksanslutna Viessmann-enheter, till exempel gaspannor och värmepumpar, och hantera inställningar för uppvärmning och tappvarmvatten. Genom Viessmanns molntjänst hämtar biblioteket enhetsinformation, övervakar konfigurationer och skickar kommandon för temperaturjusteringar och uppvärmningslägen. Det ger tillgång till mätvärden som framledningstemperatur, rumstemperatur och driftstatus. Data och funktioner som biblioteket tillhandahåller kan användas för integration med andra program, till exempel Home Assistant. Viessmanns begränsningar av antalet API-anrop gäller även för biblioteket.']), 'python3-pyvips-doc': ('Python-bindning för bildbehandlingsbiblioteket libvips (dokumentation)', ['pyvips är en Python-bindning för libvips, ett behovsstyrt bildbehandlingsbibliotek som är utformat för hög hastighet och låg minnesförbrukning.', 'Det här paketet innehåller HTML-dokumentationen för pyvips.']), 'python3-pyvlx': ('Gränssnitt till Velux KLF 200 API för styrning av fönster och enheter', ['Biblioteket ger ett gränssnitt till Velux KLF 200 för styrning av io-homecontrol-enheter, till exempel Velux-fönster och persienner. Användare kan köra fördefinierade scener som har konfigurerats i KLF 200 och öppna, stänga eller ställa in positionen för anslutna enheter. Via Velux KLF 200-gatewayen kan användare kommunicera med olika ställdon för hemautomation, inklusive solskydd, belysning och scener.']), 'python3-pytile': ('Bibliotek för att hämta data från Tiles Bluetooth-spårare', ['Biblioteket kommunicerar med Tiles inofficiella API för att hämta information från Tiles Bluetooth-spårare, bland annat deras senast kända position. Genom att regelbundet fråga molntjänsten hämtar biblioteket uppgifter som latitud, longitud och status för varje spårare. Det går också att hantera enheterna, uppdatera deras information och hämta historiska data för premiumanvändare.'])}
source = json.loads((root.parent / "DDTP-review-workbench-local-072.json").read_text())
rows = []
for name, (short, paras) in reviews.items():
    meta = next(r for r in source if r["package"] == name)
    assert sha(meta["original_short"], meta["original_long"]) == meta["source_sha256"]
    row = {k: meta[k] for k in ("package", "description_id", "description_md5", "popcon_rank", "original_short", "original_long", "source_sha256")}
    blocks = [textwrap.fill(p, 79, initial_indent=" ", subsequent_indent=" ", break_long_words=False, break_on_hyphens=False) for p in paras]
    row.update(candidate_short=short, candidate_long=(chr(10)+" ."+chr(10)).join(blocks), language_checked=True, live_source_checked=True, second_pass_checked=False, approved=False, submitted=False)
    validate(row)
    print(name, "structure", structure_issues(row["original_long"], row["candidate_long"]), "triage", triage(row)["issues"], "surface", issues(row))
    rows.append(row)
(root / "draft.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
