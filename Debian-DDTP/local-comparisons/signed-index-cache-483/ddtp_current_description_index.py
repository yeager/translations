#!/usr/bin/env python3
"""Build a verified current Forky binary-package description index."""
import fcntl
import hashlib
import json
import lzma
import re
import subprocess
import urllib.request
from pathlib import Path
from ddtp_build_debian_fallback import INDEX,verify_indexes

def signed_hashes():
 verify_indexes()
 data=subprocess.run(['gpgv','--keyring',str(INDEX/'keyring/usr/share/keyrings/debian-archive-keyring.gpg'),
                      '--output','-',str(INDEX/'InRelease')],check=True,capture_output=True).stdout.decode()
 if not re.search(r'^Codename: forky$',data,re.M):raise ValueError('Not Forky')
 section=re.search(r'(?ms)^SHA256:\n(.*?)(?=^\S|\Z)',data).group(1)
 return {p:h for line in section.splitlines() if len(parts:=line.split())==3 for h,_,p in [parts]}

def package_index(download=False):
 with (INDEX/'.current-description-index.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  return _package_index(download)

def _package_index(download=False):
 hashes=signed_hashes()
 release=hashlib.sha256((INDEX/'InRelease').read_bytes()).hexdigest()
 cache=INDEX/f'current-description-index-{release}.json'
 if cache.exists():
  raw=json.loads(cache.read_text())
  if raw['release']!=release:raise ValueError('Index cache release mismatch')
  return {p:set(v) for p,v in raw['packages'].items()}
 result={}
 remotes=sorted(p for p in hashes if re.fullmatch(r'(main|contrib)/binary-[^/]+/Packages\.xz',p))
 if not remotes:raise ValueError('No signed binary indexes')
 for remote in remotes:
   digest=hashes[remote]
   local=INDEX/f'Packages-{digest}.xz'
   # Reuse an earlier verified download if present.
   prior=list(INDEX.glob(f'Packages-*-{digest}.xz'))
   if not local.exists() and prior:local=prior[0]
   if not local.exists() and download:
    directory=remote.rsplit('/',1)[0]
    url=f'https://deb.debian.org/debian/dists/forky/{directory}/by-hash/SHA256/{digest}'
    with urllib.request.urlopen(url,timeout=90) as r:data=r.read()
    if hashlib.sha256(data).hexdigest()!=digest:raise ValueError('Package index hash mismatch')
    local.write_bytes(data)
   if not local.exists():raise FileNotFoundError(local)
   if hashlib.sha256(local.read_bytes()).hexdigest()!=digest:raise ValueError('Package index hash mismatch')
   with lzma.open(local,'rt',encoding='utf-8') as f:
    name=md5=None
    for line in f:
     if line.startswith('Package: '):name=line[9:].strip()
     elif line.startswith('Description-md5: '):md5=line[17:].strip()
     elif line=='\n':
      if name and md5:result.setdefault(name,set()).add(md5)
      name=md5=None
    if name and md5:result.setdefault(name,set()).add(md5)
 tmp=cache.with_suffix('.tmp')
 tmp.write_text(json.dumps(dict(release=release,packages={p:sorted(v) for p,v in result.items()}),separators=(',',':')))
 tmp.replace(cache)
 return result

if __name__=='__main__':
 index=package_index(download=True)
 print('Verified current package names',len(index))
