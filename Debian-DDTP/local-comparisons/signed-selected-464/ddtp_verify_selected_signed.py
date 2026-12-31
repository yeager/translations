#!/usr/bin/env python3
"""Verify selected saved revisions against the signed local Forky indexes."""
import argparse,hashlib,json,time
from pathlib import Path
from ddtp_build_debian_fallback import INDEX,descriptions,verify_indexes
from ddtp_verify_signed_publications import text_key
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import candidate_sha

def check(root,names):
 verify_indexes()
 records,rows=current_submitted_index(root)
 selected={n:rows[n] for n in names if n in rows and records[n].get('status')=='saved_verified'}
 english={};swedish={}
 for filename in ('Translation-en.xz','Translation-contrib-en.xz'):
  for md5,name,lines in descriptions(INDEX/filename):
   if name in selected and lines and lines[0].startswith('Description-en: '):
    english.setdefault((name,text_key(lines[0].split(': ',1)[1],'\n'.join(lines[1:]))),set()).add(md5)
 wanted={md5 for ids in english.values() for md5 in ids}
 for md5,_,lines in descriptions(INDEX/'Translation-sv.bz2'):
  if md5 in wanted and lines[0].startswith('Description-sv: '):
   swedish.setdefault(md5,set()).add(text_key(lines[0].split(': ',1)[1],'\n'.join(lines[1:])))
 release=hashlib.sha256((INDEX/'InRelease').read_bytes()).hexdigest()
 results=[]
 for name in sorted(names):
  if name not in selected:
   results.append(dict(package=name,status='no_verified_saved_revision',release_sha256=release));continue
  r=selected[name]
  ids=english.get((name,text_key(r['original_short'],r['original_long'])),set())
  matches=sorted(md5 for md5 in ids if text_key(r['candidate_short'],r['candidate_long']) in swedish.get(md5,set()))
  results.append(dict(package=name,source_sha256=r['source_sha256'],candidate_sha256=candidate_sha(r),
   status='signed_exact_match' if matches else 'unverified',description_md5=matches,
   release_sha256=release,checked_at=time.time()))
 return results

if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--output',type=Path,required=True)
 p.add_argument('packages',nargs='+')
 a=p.parse_args()
 results=check(Path(__file__).resolve().parent,set(a.packages))
 a.output.write_text(''.join(json.dumps(r)+'\n' for r in results))
 for r in results:print(r['package'],r['status'])
