#!/usr/bin/env python3
"""Check curated candidates' English source against the verified Debian index."""
import argparse,hashlib,json
from pathlib import Path
from ddtp_build_debian_fallback import INDEX,descriptions,verify_indexes
from ddtp_verify_signed_publications import text_key
from ddtp_queue_correct_worker import sha
from ddtp_autonomous_intake import write_json

def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--batch',required=True)
 p.add_argument('--output',required=True)
 a=p.parse_args()
 verify_indexes()
 rows=json.load(open(a.batch))
 wanted={r['package']:r for r in rows}
 found={}
 for filename in ('Translation-en.xz','Translation-contrib-en.xz'):
  for md5,name,lines in descriptions(INDEX/filename):
   if name not in wanted or not lines or not lines[0].startswith('Description-en: '):continue
   r=wanted[name]
   if (sha(r['original_short'],r['original_long'])==r['source_sha256']
       and text_key(lines[0].split(': ',1)[1],'\n'.join(lines[1:]))
       ==text_key(r['original_short'],r['original_long'])):
    found[name]=dict(description_md5=md5,source_sha256=r['source_sha256'])
 write_json(Path(a.output),dict(release_sha256=hashlib.sha256((INDEX/'InRelease').read_bytes()).hexdigest(),
                          signed_sources=found,publication_asserted=False))
 print('Exact signed source matches',len(found),'/',len(wanted))
 if len(found)!=len(wanted):raise SystemExit(1)
if __name__=='__main__':main()
