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
'python3-bioblend':('Bibliotek för CloudMan- och Galaxy-API:erna (Python 3)',[
'BioBlend är ett Python-bibliotek för att kommunicera med CloudMans och Galaxys API:er.\nBioBlend stöds och testas på:\n  · Galaxy release_14.02 och senare.\nI princip gör det möjligt att skripta och automatisera etablering och skalning av molninfrastruktur via CloudMan samt köra analyser via Galaxy. I praktiken gör det bland annat följande möjligt:\n  · Skapa ett beräkningskluster i CloudMan via ett API direkt från den lokala datorn.\n  · Återansluta till en befintlig CloudMan-instans och hantera den.\n  · Kommunicera med Galaxy via ett enkelt API.',
'Även om biblioteket gör det möjligt att kombinera dessa två tjänster till en sammanhängande enhet kan det användas med endera tjänsten oberoende av den andra. Du kan till exempel använda det enbart för att hantera CloudMan-kluster eller skripta kommunikation med en Galaxy-instans som körs på din bärbara dator.']),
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
write_json(root/'DDTP-ranked-curated-048.json',rows)
print('Curated',len(rows))
