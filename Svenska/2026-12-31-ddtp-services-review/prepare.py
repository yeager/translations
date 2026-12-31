import json
import textwrap
from pathlib import Path
from ddtp_send_parallel import validate
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage
from ddtp_surface_language import issues

root = Path(__file__).resolve().parent
source = json.loads((root.parent / 'DDTP-review-workbench-local-072.json').read_text())
reviews = {'shishi-kdc': ('Shishi-serverdemon för Kerberos v5 KDC', ['Shishi är en implementation av nätverksautentiseringssystemet Kerberos v5.', 'Paketet innehåller Shishi-servern (shishid), som är ett Key Distribution Center (KDC).']), 'stenographer-common': ('Verktyg för fullständig paketinsamling – gemensamma filer', ['Stenographer är ett verktyg som buffrar hela paket till disk för intrångsdetektering och incidenthantering. Det skriver paket från nätverkskortet (NIC) till disk med hög prestanda, hanterar borttagning av filer när disken fylls och erbjuder metoder för att snabbt läsa tillbaka specifika uppsättningar paket.', 'Paketet innehåller konfiguration som är gemensam för klient och server samt skapar den Unix-användare och grupp som behövs för drift.']), 'tang-xinetd': ('Nätverksbaserad server för kryptografisk bindning – xinetd-version', ['Tang är en tjänst som binder kryptografiska nycklar till närvaro på ett nätverk. Den erbjuder ett säkert, tillståndslöst och anonymt alternativ till tjänster för nyckeldeponering.', 'Paketet använder xinetd för att tillhandahålla tjänsten.']), 'voms-server': ('Server för Virtual Organization Membership Service', ['Virtual Organization Membership Service (VOMS) är en attributmyndighet som fungerar som centralt arkiv för behörighetsinformation om VO-användare. Den stöder indelning av användare i grupphierarkier och håller reda på deras roller och andra attribut för att utfärda betrodda attributcertifikat och SAML-assertioner som används för auktorisering i Grid-miljön.', 'Paketet tillhandahåller VOMS-tjänsten.']), 'zephyr-server-krb5': ('Den ursprungliga servern för ”Instant Message”-systemet med Kerberos 5', ['Du behöver troligen bara en server för en grupp klienter. Servern kan kräva mycket minne, särskilt vid mycket stora installationer.', 'Servern underhåller en databas med positioner och prenumerationer för alla mottagande klienter. Alla zephyrgram skickas till servern för vidarebefordran till avsedd mottagare.', 'Den här serverversionen använder Kerberos V för att autentisera meddelanden.', 'Det här är Project Athena Zephyrs aviseringssystem. Zephyr låter användare skicka meddelanden till andra användare eller grupper av användare. Inkommande Zephyr-meddelanden kan visas som fönstergram (tillfälliga X-fönster) eller som text i en terminal.']), 'rtc-testbench': ('Testmiljö för realtidskommunikation i Linux', ['Ett verktyg för validering av trafik i realtid i Ethernet-nätverk med TSN.', 'RTC Testbench stöder PROFINET, OPC/UA PubSub och andra konfigurerbara protokoll för att utvärdera robusthet och realtidsprestanda hos hårdvara och Linux nätverksstack.', 'Funktionerna omfattar trafikalstring, kontroll, spegling och prestandavalidering av säkerhetsalgoritmer. Referens- och spegelprogram kan använda XDP, RAW-socklar och andra nätverksgränssnitt i Linux för deterministisk kommunikation.'])}
rows = []
def wrap_paragraph(p):
    lines = []
    for line in p.splitlines():
        if line.startswith(' * '):
            lines.append(textwrap.fill(line[3:], 79, initial_indent='  * ', subsequent_indent='    ',
                                       break_long_words=False, break_on_hyphens=False))
        else:
            lines.append(textwrap.fill(line, 79, initial_indent=' ', subsequent_indent=' ',
                                       break_long_words=False, break_on_hyphens=False))
    return '\n'.join(lines)
for name, (short, paragraphs) in reviews.items():
    meta = next(r for r in source if r['package'] == name)
    assert sha(meta['original_short'], meta['original_long']) == meta['source_sha256']
    row = {k: meta[k] for k in ('package', 'description_id', 'description_md5', 'popcon_rank',
                                'original_short', 'original_long', 'source_sha256')}
    row.update(candidate_short=short, candidate_long=(chr(10)+" ."+chr(10)).join(map(wrap_paragraph, paragraphs)),
               language_checked=True, live_source_checked=True, second_pass_checked=False,
               approved=False, submitted=False)
    validate(row)
    print(name, 'structure', structure_issues(row['original_long'], row['candidate_long']),
          'triage', triage(row)['issues'], 'surface', issues(row))
    rows.append(row)
(root / 'draft.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2) + chr(10))
