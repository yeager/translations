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
T={}
for name,ending in [('python3-borgstore-doc','Detta är det gemensamma dokumentationspaketet.'),('python3-borgstore-server-rest','Detta är den nginx-baserade REST-servern.')]:
 T[name]=('Allmänt nyckel/värde-lager i Python',['borgstore implementerar ett allmänt nyckel/värde-lager i Python.\n .\nÖversikt\n--------\n .\nNycklar är enkla strängar som `config/main` eller `data/0123456789abcdef` `[str]` (config och data är namnrymder här). Värden är binära objekt `[bytes]`. Vid lagring accepteras även en `memoryview`, så att kopiering kan undvikas.\n .\nKlassen `Store` är det övergripande API:et, så att du bekvämt kan arbeta med nyckel/värde-lagret utan att behöva bry dig om detaljer på lägre nivå.\n .\nPaketet `backends` innehåller olika implementationer av lagringsbakändar.\n .\nPaketet `server` innehåller en REST-server som kompletterar REST-klientfunktionen i bakänden `rest`. För själva lagringen kan REST-servern använda valfri intern bakände, till exempel `posixfs`.\n .\nFunktioner i Store\n------------------\n .\n - stöder URL:er, som `file:///srv/borgstore` eller `https://myserver/path`\n - lättanvänt API på hög nivå: create/destroy, open/close, list, load/store, delete, move, soft delete/undelete, hash, defrag, ...\n - använder en bakände för lagringen\n - kan använda en extra cachebakände med konfigurerbar cachepolicy per namnrymd\n - nästling och upplösning av namn, rekursiv kataloglistning\n - insamling av statistik\n - emulering av latens och bandbredd\n .\nFunktioner i bakändarna\n-----------------------\n .\n - befintliga bakändar för lokala filsystem, sftp, REST, S3 / B2 (nativt) och många andra molnlagringsprotokoll via rclone\n - nya bakändar är enkla att implementera\n - nyckelvalidering\n - partiell inläsning och intervallförfrågningar\n - hashning av lagrade objekt (hashlib-algoritmer, t.ex. sha256 och valfritt blake3)\n - defragmentering av lagrade objekt\n - stöd för kvoter (endast `posixfs`)\n - kontroll av behörigheter (endast `posixfs`)\n .\nFunktioner i REST-servern\n-------------------------\n .\n - tillämpning av behörigheter och kvoter på serversidan\n - kontroll av överförda objekts checksummor på serversidan före lagring\n - optimering av nätverkstrafik genom arbete på serversidan:\n .\n   - hashning av lagrade objekt\n   - defragmentering av lagrade objekt\n - REST-servern kan internt använda valfri bakände för lagring, t.ex. `posixfs`\n - för REST-servern tillhandahåller vi CI-testade konfigurationer för:\n .\n   - en omvänd proxy baserad på nginx\n   - start av processen `borgstore.server` vid behov via systemd\n .\nProjektets status\n-----------------\n .\n**API:et är fortfarande instabilt och förväntas ändras under utvecklingen.**\n .\n**Så länge API:et är instabilt kommer det inte att finnas några verktyg för datamigrering, till exempel verktyg för att uppgradera data i ett befintligt lager till en ny version.**\n .\nDet finns tester som klarar de grundläggande funktionerna, så vissa funktioner fungerar redan bra.\n .\nFunktioner kan saknas och det kan finnas utrymme för optimering. Synpunkter välkomnas!\n .\nMånga möjliga bakändar saknas fortfarande. Om du vill skapa och underhålla en är bidrag välkomna.\n .\nBorg?\n-----\n .\nObservera att denna kod för närvarande **inte** används av den stabila utgåvan av BorgBackup (även kallat "borg"), utan endast av Borg 2 beta 10+ och utvecklingsgrenen master.\n .\n'+ending])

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
write_json(root/'DDTP-ranked-curated-049.json',rows)
print('Curated',len(rows))
