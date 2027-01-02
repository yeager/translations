#!/usr/bin/env python3
"""Prepare pinned local corrections for high-ranked held descriptions."""
import hashlib,json,sqlite3
from pathlib import Path
from ddtp_build_structured_336 import build
from ddtp_build_debian_fallback import INDEX,descriptions,verify_indexes
from ddtp_queue_correct_worker import candidate_sha,sha
from ddtp_send_parallel import validate

CONFIG={n:dict(source=v[0],short=v[1],sections=v[2]) for n,v in json.loads(Path('offline-review-411-texts.json').read_text()).items()}

def main():
 verify_indexes()
 db=sqlite3.connect('file:.ddtp-offline-review/queue.sqlite3?mode=ro',uri=True)
 rows={}
 for name,cfg in CONFIG.items():
  matches=db.execute("select item from jobs where package=? and source=? and status='manual_required'",(name,cfg['source'])).fetchall()
  if len(matches)==1:rows[name]=json.loads(matches[0][0])
 if set(rows)!=set(CONFIG):raise ValueError("Missing or duplicate active source")
 wanted={(n,r['description_md5']):r for n,r in rows.items()}
 verified=set()
 for f in ('Translation-en.xz','Translation-contrib-en.xz'):
  for md,n,lines in descriptions(INDEX/f):
   r=wanted.get((n,md))
   if r and lines and lines[0].startswith('Description-en: '):
    short,long=lines[0].split(': ',1)[1],'\n'.join(lines[1:])
    if ((short,long)==(r['original_short'],r['original_long'])
        and hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest()==md):
     verified.add(n)
 if verified!=set(rows):raise ValueError('Signed source mismatch')
 out=[]
 for n,r in rows.items():
  draft=build(r,CONFIG[n])
  if n=='joystick':
   old=draft['local_paragraphs'][0]
   lines=CONFIG[n]['sections'][0].splitlines()
   sample=' '+lines[0]+'\n'+'\n'.join('  '+line for line in lines[1:])
   draft['local_paragraphs'][0]=sample
   draft['structured_candidate_long']=draft['structured_candidate_long'].replace(old,sample,1)
   draft['structured_candidate_sha256']=sha(draft['local_short'],draft['structured_candidate_long'])
  draft.update(candidate_short=draft['local_short'],candidate_long=draft['structured_candidate_long'],
               previous_candidate_sha256=candidate_sha(r),advisory_only=True)
  validate(dict(draft,language_checked=True))
  out.append(draft)
 with Path('offline-review-411.json').open('w') as f:
  json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
 print('Prepared',len(out),'signed-source corrections for separate comparison')

if __name__=='__main__':main()
