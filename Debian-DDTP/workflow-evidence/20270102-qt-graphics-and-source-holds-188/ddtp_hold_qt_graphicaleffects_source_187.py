#!/usr/bin/env python3
"""Hold exact inconsistent Qt Speech source drafts pending upstream clarification."""
import hashlib,json,sqlite3,time
from pathlib import Path
from ddtp_build_debian_fallback import INDEX,descriptions
from ddtp_signed_published_sources import canonical
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_package_flags import flag

NAME='qml6-module-qt5compat-graphicaleffects'
REASON='Package names Qt5Compat graphical effects, but the English description refers only to the generic Qt5Compat / Qt Core5Compat QML module. Confirm the intended module scope before adding graphical effects. No inferred correction.'

def main():
 db=sqlite3.connect('.ddtp-offline-review/queue.sqlite3')
 rows=db.execute("select source,candidate,status,item from jobs where package=? and status in ('model_pending','assistant_compared','local_compared')",(NAME,)).fetchall()
 assert rows
 parsed=[]
 for s,c,status,raw in rows:
  i=json.loads(raw)
  assert sha(i['original_short'],i['original_long'])==s and candidate_sha(i)==c
  assert i['original_short']=='Qt 6 Qt5Compat QML module' and 'Qt Core5Compat QML module' in i['original_long']
  parsed.append(dict(source_sha256=s,candidate_sha256=c,status=status,description_md5=i['description_md5'],
                     original_short=i['original_short'],original_long=i['original_long']))
 wanted={r['description_md5'] for r in parsed};signed={}
 for path in (INDEX/'Translation-en.xz',INDEX/'Translation-contrib-en.xz'):
  for md5,pkg,lines in descriptions(path):
   if md5 not in wanted or not lines[0].startswith('Description-en: '):continue
   short,long=lines[0].split(': ',1)[1],'\n'.join(lines[1:])
   if hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest()==md5:
    signed[md5]=(canonical(short),canonical(long))
 for r in parsed:
  assert signed[r['description_md5']]==(canonical(r['original_short']),canonical(r['original_long']))
  flag(NAME,'source_comparison',REASON,r['source_sha256'],r['candidate_sha256'])
 Path('DDTP-qt-graphicaleffects-source-hold-187.json').write_text(json.dumps(dict(package=NAME,checked_at=time.time(),
   reason=REASON,source_verified_against_signed_english=True,rows=parsed,live_submission=False),ensure_ascii=False,indent=2)+'\n')
 print('Held',len(parsed),'exact inconsistent source revisions')
if __name__=='__main__':main()
