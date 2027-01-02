#!/usr/bin/env python3
"""Refresh the signed Debian index used for local fallback drafts."""
import datetime
import argparse
import email.utils
import hashlib
import os
import re
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

ROOT=Path(__file__).parent
INDEX=ROOT/'.ddtp-debian-index'
BASE='https://deb.debian.org/debian/dists/forky/'
FILES={
    'Translation-en.xz':'main/i18n/Translation-en.xz',
    'Translation-contrib-en.xz':'contrib/i18n/Translation-en.xz',
    'Translation-sv.bz2':'main/i18n/Translation-sv.bz2',
}

def fetch(url):
    with urllib.request.urlopen(url,timeout=60) as response:return response.read()

def ensure_binary_indexes(hashes):
    """Fetch signed package indexes before exposing a new Release to readers."""
    for remote,digest in sorted(hashes.items()):
        if not re.fullmatch(r'(main|contrib)/binary-[^/]+/Packages\.xz',remote):
            continue
        target=INDEX/f'Packages-{digest}.xz'
        if target.exists() and hashlib.sha256(target.read_bytes()).hexdigest()==digest:
            continue
        candidates=INDEX.glob(f'Packages-*-{digest}.xz')
        data=next((raw for p in candidates
                   if hashlib.sha256(raw:=p.read_bytes()).hexdigest()==digest),None)
        parent=remote.rsplit('/',1)[0]
        if data is None:
            data=fetch(BASE+parent+'/by-hash/SHA256/'+digest)
        if hashlib.sha256(data).hexdigest()!=digest:
            raise ValueError(f'{remote}: hash mismatch')
        with tempfile.NamedTemporaryFile(dir=INDEX,delete=False) as out:
            temporary=Path(out.name)
            out.write(data)
        try:
            os.replace(temporary,target)
        finally:
            temporary.unlink(missing_ok=True)

def verify(path):
    result=subprocess.run(['gpgv','--keyring',str(INDEX/'keyring/usr/share/keyrings/debian-archive-keyring.gpg'),
                           '--output','-',str(path)],check=True,capture_output=True)
    release=result.stdout.decode()
    if not re.search(r'^Codename: forky$',release,re.M):raise ValueError('unexpected codename')
    expires=re.search(r'^Valid-Until: (.+)$',release,re.M)
    if not expires or email.utils.parsedate_to_datetime(expires[1])<=datetime.datetime.now(datetime.timezone.utc):
        raise ValueError('missing or expired Release')
    match=re.search(r'(?ms)^SHA256:\n(.*?)(?=^\S|\Z)',release)
    if not match:raise ValueError('missing SHA256 section')
    hashes={line.split()[2]:line.split()[0] for line in match[1].splitlines() if len(line.split())==3}
    return hashes

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--force', action='store_true',
                        help='check the upstream signed release even if the cache is recent')
    args = parser.parse_args()
    INDEX.mkdir(exist_ok=True)
    current=INDEX/'InRelease'
    if current.exists():
        try:
            hashes=verify(current)
            age=datetime.datetime.now().timestamp()-current.stat().st_mtime
            if not args.force and age<86400 and all((INDEX/local).exists() and
                hashlib.sha256((INDEX/local).read_bytes()).hexdigest()==hashes.get(remote)
                for local,remote in FILES.items()):
                print('Signed indexes are current')
                ensure_binary_indexes(hashes)
                subprocess.run([sys.executable,str(ROOT/'ddtp_archive_coverage.py')],check=True)
                return
        except (ValueError,subprocess.CalledProcessError):pass
    with tempfile.TemporaryDirectory(dir=INDEX) as temp:
        temp=Path(temp)
        (temp/'InRelease').write_bytes(fetch(BASE+'InRelease'))
        hashes=verify(temp/'InRelease')
        if current.exists() and (temp/'InRelease').read_bytes() == current.read_bytes() and all(
                (INDEX/local).exists() and hashlib.sha256((INDEX/local).read_bytes()).hexdigest()==hashes.get(remote)
                for local, remote in FILES.items()):
            print('Upstream signed indexes unchanged')
            ensure_binary_indexes(hashes)
            subprocess.run([sys.executable,str(ROOT/'ddtp_archive_coverage.py')],check=True)
            return
        for local,remote in FILES.items():
            parent=remote.rsplit('/',1)[0]
            expected=hashes[remote]
            data=fetch(BASE+parent+'/by-hash/SHA256/'+expected)
            if hashlib.sha256(data).hexdigest()!=expected:raise ValueError(f'{local}: hash mismatch')
            (temp/local).write_bytes(data)
        ensure_binary_indexes(hashes)
        for local in FILES:os.replace(temp/local,INDEX/local)
        os.replace(temp/'InRelease',current)
    print('Signed indexes refreshed')
    subprocess.run([sys.executable,str(ROOT/'ddtp_archive_coverage.py')],check=True)

if __name__=='__main__':main()
