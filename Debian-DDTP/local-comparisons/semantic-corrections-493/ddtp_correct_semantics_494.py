#!/usr/bin/env python3
"""Correct specific held local drafts against their exact English sources."""
import json,sqlite3,textwrap
from ddtp_offline_review import ROOT,structured_target
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK

def main():
 changes={
 'libedata-book-1.2-27t64':('Backend library for evolution address books',
  'Bakändesbibliotek för adressböcker i Evolution',
  'Detta paket innehåller ett bakändesbibliotek för adressböcker i Evolution.'),
 'libmate-panel-applet-4-1':('library for MATE Panel applets',
  'Bibliotek för panelprogram till MATE Panel',
  'Detta paket innehåller biblioteket för panelprogram till MATE Panel.'),
 'python3-h11':('Pure-Python, bring-your-own-I/O implementation of HTTP/1.1 (Python 3)',
  'HTTP/1.1-implementation i ren Python med egen I/O (Python 3)',None),
 }
 db=sqlite3.connect(ROOT/'.ddtp-offline-review/queue.sqlite3'); out=[]
 for name,(expected,short,tail) in changes.items():
  rows=db.execute("SELECT item,evidence FROM jobs WHERE package=? AND status='needs_check'",(name,)).fetchall()
  if len(rows)!=1:continue
  i,e=map(json.loads,rows[0]);v=e.get('separate_local_comparison',{})
  if (i['original_short']!=expected or i.get('live_source_checked') or
      v.get('passed') is not False or v.get('model')!='qwen3-local' or
      sha(i['original_short'],i['original_long'])!=i['source_sha256'] or
      requires_scope_review(i['original_short'],i['original_long']) or
      RISK.search(i['original_short']+' '+i['original_long'])):continue
  long=i['candidate_long']
  if tail:
   head,sep,last=long.rpartition('\n .\n')
   if not sep or not last.strip().startswith(('Detta paket innehåller','Detta paket är ett')):continue
   long=head+sep+textwrap.fill(tail,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False)
  long='\n .\n'.join(textwrap.fill(' '.join(p.split()),79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in long.split('\n .\n'))
  i.update(local_short=short,candidate_short=short,candidate_long=long,
   structured_candidate_long=long,structured_source_sha256=i['source_sha256'],
   structured_candidate_sha256=sha(short,long),advisory_only=True)
  if structured_target(i):out.append(i)
 (ROOT/'DDTP-semantic-corrections-494.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
 print('Prepared',len(out),[r['package'] for r in out])
if __name__=='__main__':main()
