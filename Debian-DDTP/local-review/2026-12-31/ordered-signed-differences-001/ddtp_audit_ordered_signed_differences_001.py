#!/usr/bin/env python3
"""Compare ordered live readbacks with different signed Forky Swedish text."""
import json, hashlib
from pathlib import Path
from collections import defaultdict
from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_verify_signed_publications import text_key
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_content_scope import requires_scope_review
from ddtp_autonomous_intake import write_json

ROOT=Path(__file__).resolve().parent

def main():
 verify_indexes()
 signed=json.loads((ROOT/'DDTP-signed-exact-publication.json').read_text())
 assert signed['release_sha256']==hashlib.sha256((INDEX/'InRelease').read_bytes()).hexdigest()
 audit=json.loads((ROOT/'DDTP-assistant-chain-audit.json').read_text())
 keys={tuple(k) for k in audit['verified_keys']}
 records,rows=current_submitted_index(ROOT)
 selected=[]
 for r in signed['rows']:
  key=(r['package'],r['source_sha256'],r['candidate_sha256'])
  row=rows.get(key[0])
  if r['status']!='signed_other_translation' or key not in keys or not row:continue
  if row['source_sha256']!=key[1] or candidate_sha(row)!=key[2]:continue
  if sha(row['original_short'],row['original_long'])!=key[1]:continue
  if requires_scope_review(row['original_short'],row['original_long']):continue
  selected.append((r,row))
 wanted={md5 for r,_ in selected for md5 in r['description_md5']}
 sv=defaultdict(list)
 for md5,_,lines in descriptions(INDEX/'Translation-sv.bz2'):
  if md5 in wanted and lines and lines[0].startswith('Description-sv: '):
   sv[md5].append(dict(short=lines[0].split(': ',1)[1],long='\n'.join(lines[1:])))
 out=[]
 for r,row in selected:
  out.append(dict(package=r['package'],popcon_rank=row.get('popcon_rank'),
   source_sha256=r['source_sha256'],candidate_sha256=r['candidate_sha256'],
   original_short=row['original_short'],original_long=row['original_long'],
   candidate_short=row['candidate_short'],candidate_long=row['candidate_long'],
   signed_translations=[dict(description_md5=m,**v) for m in r['description_md5'] for v in sv[m]]))
 out.sort(key=lambda r:(r.get('popcon_rank') or 2**31,r['package']))
 write_json(ROOT/'DDTP-ordered-signed-differences-001.json',dict(
  release_sha256=signed['release_sha256'],scope='Signed Forky vs exact recorded live revisions',
  rows=out))
 print('Compared',len(out),'signed differences')
if __name__=='__main__':main()
