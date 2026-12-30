#!/usr/bin/env python3
"""Prepare exact-source translations through verified package aliases."""
import hashlib,json,textwrap,time
from pathlib import Path
from ddtp_build_debian_fallback import INDEX,descriptions,verify_indexes
from ddtp_send_parallel import verify_description,validate
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_autonomous_intake import write_json
ROOT=Path(__file__).resolve().parent
TEXT={
 'libusb-0.1-4':('USB-programmeringsbibliotek för användarrymden',[
  'Bibliotek för att programmera USB-program utan kunskap om Linuxkärnans interna funktioner.',
  'Detta paket innehåller det som behövs för att köra program som använder biblioteket.']),
 'libgtk-3-0t64':('Bibliotek för grafiska användargränssnitt med GTK',[
  'GTK är en plattformsoberoende verktygslåda för att skapa grafiska användargränssnitt. Med en komplett uppsättning gränssnittskomponenter passar GTK för projekt från små fristående verktyg till kompletta programpaket.',
  'Detta paket innehåller de delade biblioteken.'])}
def main():
 verify_indexes()
 evidence={r['alias']:r for r in json.loads((ROOT/'DDTP-priority-alias-audit-197.json').read_text())
           if r['status']=='source_verified' and not r['published']}
 sources={}
 for path in (INDEX/'Translation-en.xz',INDEX/'Translation-contrib-en.xz'):
  for md5,name,lines in descriptions(path):
   if name not in TEXT or not lines or not lines[0].startswith('Description-en: '):continue
   short=lines[0].split(': ',1)[1];long='\n'.join(lines[1:])
   if hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest()==md5:
    sources[name]=(md5,short,long)
 rows=[]
 for name,(short,paras) in TEXT.items():
  md5,en,long=sources[name];e=evidence[name]
  assert md5==e['description_md5'] and not requires_scope_review(en,long) and not RISK.search(en+' '+long)
  desc,published=verify_description(dict(package=name,description_id=e['description_id'],
      original_short=en,original_long=long),delay=10,with_publication=True)
  assert desc==e['description_id'] and not published
  sv='\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',
       break_long_words=False,break_on_hyphens=False) for p in paras)
  row=dict(package=name,description_md5=md5,description_id=desc,original_short=en,
    original_long=long,source_sha256=sha(en,long),candidate_short=short,candidate_long=sv,
    popcon_rank=next(r['popcon_rank'] for r in json.loads((ROOT/'DDTP-priority-live-queue-audit-196.json').read_text())['rows'] if r['package']==e['primary']),
    source_shared_with=e['primary'],live_source_checked=True,language_checked=True,
    review_stage='yeager_local',review_note='Compared source meaning, paragraph structure and technical terminology for the shared description.')
  validate(row)
  assert not structure_issues(long,sv) and not issues(row)
  rows.append(row)
 dest=ROOT/'DDTP-ranked-curated-198.json'
 if dest.exists():raise FileExistsError(dest)
 write_json(dest,rows)
 print('Source-compared alias drafts',len(rows))
if __name__=='__main__':main()
