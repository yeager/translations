#!/usr/bin/env python3
"""Read-only exact-hash cross-reference of bad drafts and staged corrections."""
import hashlib,json,sqlite3,time
from pathlib import Path
from ddtp_build_debian_fallback import INDEX,descriptions
from ddtp_signed_published_sources import canonical
from ddtp_source_identity import source_identity
from ddtp_package_flags import blocked_revisions
from ddtp_queue_correct_worker import sha,candidate_sha
NAMES=('fwupd','libqt6svg6','libqt6dbus6','libqt6widgets6','libqt6quickcontrols2-6','libqt6quicktemplates2-6','qml6-module-qtquick','qml6-module-qtquick-controls','libqt6core5compat6','libqt6qmlmeta6','qt6-svg-plugins','libqt6xml6','libqt6multimedia6')
def main():
 db=sqlite3.connect('.ddtp-offline-review/queue.sqlite3');blocked=blocked_revisions();pairs=[];wanted=set()
 for name in NAMES:
  rows=db.execute("select source,candidate,status,item from jobs where package=? and status in ('model_pending','staged','staging','assistant_compared','existing_stage','superseded')",(name,)).fetchall()
  parsed=[]
  for s,c,st,raw in rows:
   i=json.loads(raw);assert sha(i['original_short'],i['original_long'])==s and candidate_sha(i)==c
   wanted.add(i['description_md5'])
   parsed.append(dict(source=s,candidate=c,status=st,item=i,held=(name,s,c) in blocked))
  pairs.append((name,parsed))
 signed={}
 for path in (INDEX/'Translation-en.xz',INDEX/'Translation-contrib-en.xz'):
  for md5,pkg,lines in descriptions(path):
   if md5 not in wanted or not lines[0].startswith('Description-en: '):continue
   short,long=lines[0].split(': ',1)[1],'\n'.join(lines[1:])
   if hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest()==md5:
    signed[md5]=(canonical(short),canonical(long))
 out=[]
 for name,rows in pairs:
  for bad in (r for r in rows if r['held'] and r['status'] in ('model_pending','superseded')):
   bi=bad['item'];assert signed[bi['description_md5']]==(canonical(bi['original_short']),canonical(bi['original_long']))
   matches=[r for r in rows if r['status'] in ('staged','staging','existing_stage') and source_identity(r['item'])==source_identity(bi)]
   out.append(dict(package=name,description_md5=bi['description_md5'],
     held_source_sha256=bad['source'],held_candidate_sha256=bad['candidate'],held_short=bi['candidate_short'],
     signed_english_canonical_match=True,staged_matches=[dict(source_sha256=r['source'],candidate_sha256=r['candidate'],status=r['status'],independent_hold=r['held'],short=r['item']['candidate_short'],long_sha256=hashlib.sha256(r['item']['candidate_long'].encode()).hexdigest()) for r in matches]))
 Path('DDTP-qt-firmware-holds-182.json').write_text(json.dumps(dict(checked_at=time.time(),rows=out,publication_verified=False),ensure_ascii=False,indent=2)+'\n')
 print('Held exact drafts',len(out),'with staged equivalents',sum(bool(r['staged_matches']) for r in out))
if __name__=='__main__':main()
