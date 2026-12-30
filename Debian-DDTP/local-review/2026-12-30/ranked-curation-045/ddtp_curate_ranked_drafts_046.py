#!/usr/bin/env python3
"""Source-compared Swedish drafts from the live-preflight candidate list."""
import json,re,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_autonomous_intake import write_json
root=Path(__file__).resolve().parent
T={
'python3-apsystems-ez1':('Gränssnitt för APsystems EZ1-mikroväxelriktarnas lokala API',[
'Detta paket tillhandahåller ett Python-bibliotek för att kommunicera med APsystems EZ1-mikroväxelriktare. Det ger ett praktiskt sätt att kommunicera med mikroväxelriktaren över det lokala nätverket och läsa och ställa in olika enhetsparametrar, såsom effektstatus, larminformation, enhetsinformation och effektgränser.',
'Funktioner\n - Hämta detaljerad enhetsinformation\n - Hämta larminformation\n - Hämta utdata (uteffekt, energimätningar)\n - Ställa in och läsa maximala effektgränser (30 W till 800 W)\n - Hantera enhetens effektstatus (sleep_mode/on/off)\n - Beräkna sammanlagd uteffekt och totalt genererad energi',
'Detta paket är ett beroende för Home Assistant.']),
'python3-avea':('Styr Elgato Avea-lampor via Bluetooth Low Energy',[
'Gränssnitt till det styrnings- och tillståndsprotokoll som används av Elgato Avea-lampor.',
'Det kan hitta närliggande lampor eller ansluta till en lampa via dess Bluetooth-adress. Gränssnittet kan läsa och ställa in ljusstyrka, färg och lampans namn, med stöd för RGB-värden och separata kanaler för vitt, rött, grönt och blått.',
'Färgändringar kan tillämpas omedelbart eller som mjuka övergångar med angiven varaktighet och uppdateringsfrekvens. Aktuell färg och ljusstyrka kan avläsas tillsammans med lampans Bluetooth-adress, firmwareversion, serienummer, hårdvarurevision och tillverkarnamn.',
'Kommunikationen med Avea-lampan sker via Bluetooth Low Energy med dess styrtjänst och karakteristik. Tillståndsaviseringar från lampan används för att uppdatera de rapporterade värdena.']),
}

rows=[]
for r in map(json.loads,(root/'DDTP-popcon-fallback-072-live-preflight.jsonl').read_text().splitlines()):
 n=r['package']
 if n not in T or any(r['source_sha256']==p['source_sha256'] and n==p['package'] for p in rows):continue
 short,paras=T[n]
 long='\n .\n'.join('\n'.join(textwrap.fill(line,75,initial_indent=' ' if not line.startswith(' - ') else ' - ',subsequent_indent='   ' if line.startswith(' - ') else ' ',break_on_hyphens=False) for line in p.splitlines()) for p in paras)
 row={k:r[k] for k in ('package','popcon_rank','description_md5','description_id','original_short','original_long','source_sha256')}
 row.update(candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=True,live_source_checked=True,review_stage='yeager_local',advisory_only=True,review_note='Compared source meaning, identifiers and paragraph structure with the Swedish draft.')
 validate(row)
 assert sha(row['original_short'],row['original_long'])==row['source_sha256']
 assert not structure_issues(row['original_long'],long),(n,structure_issues(row['original_long'],long))
 assert not issues(row),(n,issues(row))
 rows.append(row)
assert len(rows)==len(T)
write_json(root/'DDTP-ranked-curated-046.json',rows)
print('Curated',len(rows))
