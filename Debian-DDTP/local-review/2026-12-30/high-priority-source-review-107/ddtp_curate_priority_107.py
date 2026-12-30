#!/usr/bin/env python3
"""Source-compare high-priority missing Swedish descriptions before staging."""
import hashlib
import json
import time
import textwrap
from pathlib import Path
import konvertera_popcon_batch as converter
from ddtp_build_debian_fallback import INDEX,descriptions,verify_indexes
from ddtp_queue_correct_worker import sha,dc
from ddtp_queue_review_corrected import canon
from ddtp_send_parallel import validate,published_in_swedish
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
ROOT=Path(__file__).resolve().parent
TEXT={
 'libacl1':('Delat bibliotek för åtkomstkontrollistor',[
  'Paketet innehåller det delade biblioteket med funktionerna enligt utkast 17 till POSIX 1003.1e för att hantera åtkomstkontrollistor.']),
 'libsystemd0':('Verktygsbibliotek för systemd',[
  'Biblioteket tillhandahåller API:er för kommunikation med olika systemkomponenter, såsom systemjournalen, systemets tjänstehanterare och D-Bus.']),
 'libaudit-common':('Gemensamma filer för dynamiskt bibliotek för säkerhetsgranskning',[
  'Paketet innehåller konfigurationsfilen libaudit.conf, som libaudit behöver, och tillhörande manualsida.']),
}
def main():
 verify_indexes()
 sv={m for m,_,_ in descriptions(INDEX/'Translation-sv.bz2')}
 sources={}
 for file in ('Translation-en.xz','Translation-contrib-en.xz'):
  for md,name,lines in descriptions(INDEX/file):
   if name not in TEXT or not lines or not lines[0].startswith('Description-en: '):continue
   short=lines[0].split(': ',1)[1]; long='\n'.join(lines[1:])
   if hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest()==md:
    sources[name]=(md,short,long)
 pending={r['package'] for r in dc.DDTSSClient('sv').get_package_statuses()['pending_review']}
 original_get=converter.get
 def paced(url):
  time.sleep(2);return original_get(url)
 converter.get=paced
 out=[];checks=[]
 for rank,(name,(svshort,paras)) in zip((2,11,18),TEXT.items(),strict=True):
  md,short,long=sources[name]
  if md in sv or name in pending:
   checks.append(dict(package=name,state='published_or_pending'));continue
  if requires_scope_review(short,long) or RISK.search(short+' '+long):
   checks.append(dict(package=name,state='scope_held'));continue
  draft=dict(original_short=short,original_paragraphs=converter.paragraphs(long))
  try:
   desc,live_short,live_long=converter.public_source(name,draft,max_ids=12)
  except ValueError as exc:
   checks.append(dict(package=name,state='source_unavailable',reason=str(exc)));continue
  time.sleep(2)
  if published_in_swedish(desc):
   checks.append(dict(package=name,state='already_published',description_id=desc));continue
  assert canon(short)==canon(live_short) and canon(long)==canon(live_long)
  target='\n .\n'.join(textwrap.fill(p,75,initial_indent=' ',subsequent_indent=' ',
           break_long_words=False,break_on_hyphens=False) for p in paras)
  row=dict(package=name,popcon_rank=rank,description_md5=md,description_id=desc,
    original_short=live_short,original_long=live_long,source_sha256=sha(live_short,live_long),
    candidate_short=svshort,candidate_long=target,language_checked=True,second_pass_checked=True,
    live_source_checked=True,review_stage='yeager_local',
    review_note='Assistant compared signed and live English with Swedish terminology and complete claims.')
  validate(row)
  assert not structure_issues(live_long,target) and not issues(row)
  out.append(row);checks.append(dict(package=name,state='locally_reviewed',description_id=desc))
 for path,data in [('DDTP-ranked-curated-107.json',out),('DDTP-priority-preflight-107.json',checks)]:
  dest=ROOT/path
  if dest.exists():raise FileExistsError(dest)
  dest.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
 print('Reviewed',len(out),'of',len(TEXT),checks,flush=True)
if __name__=='__main__':main()
