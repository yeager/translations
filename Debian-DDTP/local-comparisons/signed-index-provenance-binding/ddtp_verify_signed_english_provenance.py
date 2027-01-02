#!/usr/bin/env python3
"""Verify batch English bytes against the current authenticated Debian indexes."""
import argparse, hashlib, json
from pathlib import Path
from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
from ddtp_queue_correct_worker import sha, candidate_sha

def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('batches',type=Path,nargs='+')
 p.add_argument('--output',type=Path,required=True)
 args=p.parse_args()
 verify_indexes()
 release=hashlib.sha256((INDEX/'InRelease').read_bytes()).hexdigest()
 wanted={}; batches=[]
 for batch in args.batches:
  raw=batch.read_bytes()
  batches.append(dict(file=batch.name,sha256=hashlib.sha256(raw).hexdigest()))
  for row in json.loads(raw):
   key=(row['package'],row['description_md5'])
   if key in wanted:raise ValueError('Duplicate '+str(key))
   wanted[key]=(batch.name,row)
 found={}
 for filename in ('Translation-en.xz','Translation-contrib-en.xz'):
  for md5,name,lines in descriptions(INDEX/filename):
   key=(name,md5)
   if key not in wanted or not lines or not lines[0].startswith('Description-en: '):continue
   batch,row=wanted[key]
   short=lines[0].split(': ',1)[1]; long='\n'.join(lines[1:])
   if (short,long)!=(row['original_short'],row['original_long']):
    raise ValueError('English bytes differ: '+name)
   if hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest()!=md5 or sha(short,long)!=row['source_sha256']:
    raise ValueError('Source hash differs: '+name)
   found[key]=dict(package=name,description_md5=md5,source_sha256=sha(short,long),
       candidate_sha256=candidate_sha(row),batch=batch,index=filename,
       inherited_release_sha256=row.get('signed_release_sha256'))
 if found.keys()!=wanted.keys():raise ValueError('Missing signed English descriptions')
 index_hashes={}
 for filename in ('Translation-en.xz','Translation-contrib-en.xz'):
  with (INDEX/filename).open('rb') as index:
   index_hashes[filename]=hashlib.file_digest(index,'sha256').hexdigest()
 output=dict(release_sha256=release,index_sha256=index_hashes,verification='gpgv and signed index SHA256, exact English bytes and MD5',
             batches=batches,rows=[found[k] for k in sorted(found)],scope='Source provenance only; no DDTSS action')
 with args.output.open('x') as out:json.dump(output,out,ensure_ascii=False,indent=2);out.write('\n')
 print('Verified',len(found),'signed English descriptions')

if __name__=='__main__':main()
