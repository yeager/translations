#!/usr/bin/env python3
"""Correct specific held local drafts without changing the source revision."""
import json,sqlite3,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_offline_review import ROOT,structured_target
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK

NAMES=('mate-screensaver-common','mate-power-manager-common','libmateweather-common','eom-common')
def main():
 db=sqlite3.connect(ROOT/'.ddtp-offline-review/queue.sqlite3')
 output=[]
 for name in NAMES:
  rows=db.execute("SELECT item,evidence FROM jobs WHERE package=? AND status='needs_check'",(name,)).fetchall()
  if len(rows)!=1:continue
  raw,evidence=rows[0]; row=json.loads(raw); e=json.loads(evidence or '{}')
  if (row.get('live_source_checked') or e.get('status')!='local_assistant_compared'
      or e.get('separate_local_comparison',{}).get('model')!='qwen3-local'
      or e.get('separate_local_comparison',{}).get('passed') is not False or 'architecture' not in row['original_long'].lower()
      or 'arkitekturoberoende' not in row['candidate_long'].lower()
      or requires_scope_review(row['original_short'],row['original_long'])
      or RISK.search(row['original_short']+' '+row['original_long'])):continue
  if sha(row['original_short'],row['original_long'])!=row['source_sha256']:continue
  short=row['candidate_short']
  head,sep,tail=row['candidate_long'].rpartition('\n .\n')
  if not sep or not tail.startswith(' Detta paket innehåller de arkitekturoberoende '):continue
  noun='datafilerna för Konqueror' if name=='konqueror-data' else 'filerna'
  long=head+sep+textwrap.fill('Detta paket innehåller '+noun+' som är oberoende av arkitektur.',79,initial_indent=' ',subsequent_indent=' ',break_long_words=False)
  if name=='mate-power-manager-common':
   long=long.replace('för processor,','för processor (CPU),')
   long='\n .\n'.join(textwrap.fill(' '.join(p.split()),79,initial_indent=' ',subsequent_indent=' ',break_long_words=False) for p in long.split('\n .\n'))
  if name=='marco-common':
   short='Lättviktig GTK+-baserad fönsterhanterare för MATE (gemensamma filer)'
  if long==row['candidate_long'] and short==row['candidate_short']:continue
  row.update(local_short=short,candidate_short=short,candidate_long=long,
   structured_candidate_long=long,structured_source_sha256=row['source_sha256'],
   structured_candidate_sha256=sha(short,long),advisory_only=True)
  if not structured_target(row):continue
  output.append(row)
 with (ROOT/'DDTP-arch-wording-490.json').open('w') as f:
  json.dump(output,f,ensure_ascii=False,indent=2);f.write('\n')
 print('Prepared',len(output),[r['package'] for r in output])
if __name__=='__main__':main()
