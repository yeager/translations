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
'python-textparser-doc':('Texttolkningsbibliotek för egna tolkar (gemensam dokumentation)',[
'textparser är ett snabbt och lättviktigt bibliotek för att bygga egna tolkar och skapa syntaxträd från strukturerad text. Det tillhandahåller en tokenizer och ett antal sammansättningsbara grammatikprimitiver för att definiera tolkare.',
'Detta är den gemensamma dokumentationen.']),
'python-url-matcher-doc':('Bibliotek som kopplar URL:er till resurser (dokumentation)',[
'url-matcher är ett snabbt och lättviktigt bibliotek för att koppla URL:er till resurser. Regler definieras med enkla mönsterdefinitioner. Det är enklare och snabbare än att använda reguljära uttryck när reglerna omfattar många domäner.',
'Detta paket innehåller dokumentation för python3-url-matcher.']),
'python-valkey-doc':('Python-gränssnitt till nyckel/värde-lagret Valkey (dokumentation)',[
'Valkey-py är det officiella Python-klientbiblioteket för Valkey, baserat på en förgrening av redis-py.']),
'python-web-poet-doc':('Kärnbibliotek för sidobjekt vid webbinsamling (dokumentationspaket)',[
'web-poet är en Python-implementation av mönstret med sidobjekt för webbinsamling. Det gör det möjligt att skriva portabel och återanvändbar kod för att tolka webbsidor.',
'Detta paket innehåller dokumentation för python3-web-poet.']),
'python3-adax-local':('Bibliotek för kommunikation med Adax värmesystem',[
'Detta paket tillhandahåller ett bibliotek för lokal kommunikation med Adax värmesystem.',
'Detta paket innehåller modulen för Python 3.x.']),
'python3-adios4dolfinx':('ADIOS2-omslag för DOLFINx (Python 3)',[
'adios4dolfinx är ett tillägg till DOLFINx för att spara nät, nätmarkörer och funktioner som kontrollpunkter med ADIOS2.',
'Koden använder Python-omslagen för adios2 för att skriva DOLFINx-objekt till fil och stöder kontrollpunkter av typen N-till-M (återställbara) och N-till-N (ögonblicksbilder). ',
'För skalbarhet använder koden MPI:s grannskapskollektiver för kommunikation mellan processer.',
'Detta paket installerar biblioteket för Python 3.']),
'python3-adjutant':('Administrationsramverk för OpenStack – Python-filer',[
'Adjutant är ett administrationsramverk som kopplar affärslogiken i ett publikt moln (kanske ett ERP-system eller ett eget system) till en OpenStack-installation. Adjutant tillhandahåller bland annat användarregistrering, lösenordsåterställning och rollhantering, allt som självbetjäning.',
'Detta paket innehåller Python-filerna och biblioteken.']),
'python3-adjutant-ui':('Administrationsramverk för OpenStack – insticksmodul för Horizon-panelen',[
'Adjutant är ett administrationsramverk som kopplar affärslogiken i ett publikt moln (kanske ett ERP-system eller ett eget system) till en OpenStack-installation. Adjutant tillhandahåller bland annat användarregistrering, lösenordsåterställning och rollhantering, allt som självbetjäning.',
'Detta paket innehåller insticksmodulen för OpenStack Horizon-panelen.']),
}
rows=[]
for r in map(json.loads,(root/'DDTP-popcon-fallback-072-live-preflight.jsonl').read_text().splitlines()):
 n=r['package']
 if n not in T or any(r['source_sha256']==p['source_sha256'] and n==p['package'] for p in rows):continue
 short,paras=T[n]
 long='\n .\n'.join(textwrap.fill(p,75,initial_indent=' ',subsequent_indent=' ',break_on_hyphens=False) for p in paras)
 row={k:r[k] for k in ('package','popcon_rank','description_md5','description_id','original_short','original_long','source_sha256')}
 row.update(candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=True,live_source_checked=True,review_stage='yeager_local',advisory_only=True,review_note='Compared source meaning, identifiers and paragraph structure with the Swedish draft.')
 validate(row)
 assert sha(row['original_short'],row['original_long'])==row['source_sha256']
 assert not structure_issues(row['original_long'],long),(n,structure_issues(row['original_long'],long))
 assert not issues(row),(n,issues(row))
 rows.append(row)
assert len(rows)==len(T)
write_json(root/'DDTP-ranked-curated-042.json',rows)
print('Curated',len(rows))
