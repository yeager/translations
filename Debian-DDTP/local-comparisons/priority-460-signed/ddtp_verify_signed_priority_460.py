#!/usr/bin/env python3
"""Verify selected exact revisions against the locally signed Forky indexes."""
from pathlib import Path
import hashlib,json,time
from ddtp_build_debian_fallback import INDEX,descriptions,verify_indexes
from ddtp_verify_signed_publications import text_key
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import candidate_sha

ROOT=Path(__file__).resolve().parent
def main():
 verify_indexes()
 _,rows=current_submitted_index(ROOT)
 names={'python3-minimal','sysvinit-utils','psmisc'}
 en={};sv={}
 for f in ['Translation-en.xz','Translation-contrib-en.xz']:
  for md5,p,lines in descriptions(INDEX/f):
   if p in names and lines[0].startswith('Description-en: '):
    en.setdefault((p,text_key(lines[0].split(': ',1)[1],'\n'.join(lines[1:]))),set()).add(md5)
 wanted={m for ids in en.values() for m in ids}
 for md5,p,lines in descriptions(INDEX/'Translation-sv.bz2'):
  if md5 in wanted and lines[0].startswith('Description-sv: '):
   sv.setdefault(md5,set()).add(text_key(lines[0].split(': ',1)[1],'\n'.join(lines[1:])))
 results=[]
 for name in sorted(names):
  r=rows[name]
  ids=en.get((name,text_key(r['original_short'],r['original_long'])),set())
  matches=sorted(m for m in ids if text_key(r['candidate_short'],r['candidate_long']) in sv.get(m,set()))
  results.append(dict(package=name,source_sha256=r['source_sha256'],candidate_sha256=candidate_sha(r),
   status='signed_exact_match' if matches else 'unverified',description_md5=matches,
   release_sha256=hashlib.sha256((INDEX/'InRelease').read_bytes()).hexdigest(),timestamp=time.time()))
 (ROOT/'DDTP-priority-460-signed-readbacks.jsonl').write_text(''.join(json.dumps(r)+'\n' for r in results))
 for r in results:print(r['package'],r['status'])
if __name__=='__main__':main()
