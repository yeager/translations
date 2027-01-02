#!/usr/bin/env python3
"""Build unapproved drafts from signed Debian translation indexes."""
from ddtp_batch_paths import archive_batches, matching_batches
import argparse
import bz2
import csv
import hashlib
import json
import lzma
import re
import subprocess
from pathlib import Path

ROOT=Path(__file__).parent
INDEX=ROOT/'.ddtp-debian-index'

def draft_revisions(paths):
    """Track local work only. The DDTSS queue inventory is a separate census."""
    from ddtp_used_revisions import collect
    return collect(paths)

def verify_indexes():
    subprocess.run(['gpgv','--keyring',str(INDEX/'keyring/usr/share/keyrings/debian-archive-keyring.gpg'),
                    '--output','/dev/null',str(INDEX/'InRelease')],
                   check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
    # Release was extracted from this signed InRelease by gpgv.
    signed=subprocess.run(['gpgv','--keyring',str(INDEX/'keyring/usr/share/keyrings/debian-archive-keyring.gpg'),
                           '--output','-',str(INDEX/'InRelease')],check=True,capture_output=True).stdout.decode()
    match=re.search(r'(?ms)^SHA256:\n(.*?)(?=^\S|\Z)',signed)
    if not match:raise ValueError('missing signed SHA256 section')
    hashes={line.split()[2]:line.split()[0] for line in match.group(1).splitlines() if len(line.split())==3}
    for local,remote in [('Translation-en.xz','main/i18n/Translation-en.xz'),
                         ('Translation-contrib-en.xz','contrib/i18n/Translation-en.xz'),
                         ('Translation-sv.bz2','main/i18n/Translation-sv.bz2')]:
        if hashlib.sha256((INDEX/local).read_bytes()).hexdigest()!=hashes.get(remote):
            raise ValueError(f'{local}: signed hash mismatch')

def descriptions(path):
    opener=bz2.open if path.suffix=='.bz2' else lzma.open
    with opener(path,'rt',encoding='utf-8') as f:
        for record in f.read().split('\n\n'):
            lines=record.splitlines()
            if len(lines)<3 or not lines[0].startswith('Package: ') or not lines[1].startswith('Description-md5: '):
                continue
            yield lines[1].split(': ',1)[1],lines[0].split(': ',1)[1],lines[2:]

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--output',type=Path,required=True)
    ap.add_argument('--limit',type=int,default=500)
    args=ap.parse_args()
    if not 1<=args.limit<=500 or args.output.exists():ap.error('invalid limit or output exists')
    verify_indexes()
    sv={md5 for md5,_,_ in descriptions(INDEX/'Translation-sv.bz2')}
    english={};long_by_md5={}
    for path in (INDEX/'Translation-en.xz',INDEX/'Translation-contrib-en.xz'):
        for md5,package,lines in descriptions(path):
            if not lines or not lines[0].startswith('Description-en: '):continue
            short=lines[0].split(': ',1)[1]
            long='\n'.join(lines[1:])
            if not long or hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest()!=md5:continue
            parts=[re.sub(r'\s+',' ',p).strip() for p in re.split(r'\n[ \t]*\.[ \t]*\n',long)]
            english[md5]=(short,parts)
            long_by_md5[md5]=long
    from ddtp_used_revisions import used as revision_used
    from ddtp_build_ubuntu_archive_queue import build as ubuntu_queue
    from ddtp_content_scope import requires_scope_review
    from ddtp_local_translate import RISK
    patterns=('DDTP-popcon-batch-*-utkast.json','DDTP-debian-fallback-*-utkast.json',
              'DDTP-batch-*-ready.json','DDTP-fullko-qa-*-approved.json',
              'DDTP-fullko-qa-*-existing.json','DDTP-archive-yeager-reviewed-[0-9][0-9][0-9].json')
    # The DDTSS inventory is a census of pending translations, not a local
    # draft ledger. Live pending text must still be checked before submission.
    used_index=draft_revisions(p for pattern in patterns for p in matching_batches(ROOT, pattern))
    ubuntu_by_md5={}
    flags={}
    ranking = ROOT/'.ddtp-current-popcon.tsv'
    if ranking.exists():
        with ranking.open() as f:
            ranked=sorted(csv.DictReader(f,delimiter='\t'),key=lambda r:int(r['popcon_rank']))
        # Prefer exact current Ubuntu matches when their prior automated checks
        # have no flags. Flagged matches remain eligible for a fresh local draft.
        with (ROOT/'ubuntu_debian_forky_kandidater.jsonl').open() as f:
            ubuntu_rows,_=ubuntu_queue(INDEX,ranked,(json.loads(line) for line in f if line.strip()))
        with (ROOT/'ubuntu_forky_kandidater_kvalitetsflaggor.tsv').open() as f:
            flags={r['beskrivnings_md5']:int(r['antal_flaggor']) for r in csv.DictReader(f,delimiter='\t')}
        ubuntu_by_md5={r['description_md5']:r for r in ubuntu_rows}
        ubuntu_md5={m for m in ubuntu_by_md5 if flags.get(m,0)==0}
        for row in ranked:
            row['ubuntu_fullmatchning']='ja' if row['beskrivnings_md5'] in ubuntu_md5 else 'nej'
    else:
        with (ROOT/'popcon_forky_svensk_arbetko.tsv').open() as f:
            ranked=sorted(csv.DictReader(f,delimiter='\t'),key=lambda r:int(r['popcon_rank']))
    result=[];seen=set(sv);seen_names=set()
    for row in ranked:
        md5=row['beskrivnings_md5'];name=row['paket']
        if (name in seen_names or row['i_Translation_sv']!='nej' or row['ubuntu_fullmatchning']!='nej'
                or md5 in seen or md5 not in english):
            continue
        short,parts=english[md5]
        source_sha=hashlib.sha256((short+'\n'+long_by_md5[md5]).encode()).hexdigest()
        if revision_used(used_index,name,md5,source_sha):continue
        if requires_scope_review(short,' '.join(parts)):continue
        if RISK.search(short+' '+' '.join(parts)):continue
        item=dict(package=name,description_md5=md5,popcon_rank=int(row['popcon_rank']),
                           original_short=short,original_paragraphs=parts,
                           provenance='signed Debian forky Translation-en',
                           language_checked=False,second_pass_checked=False,live_source_checked=False)
        if md5 in ubuntu_by_md5:
            u=ubuntu_by_md5[md5]
            item.update(ubuntu_candidate_short=u['candidate_short'],
                        ubuntu_candidate_paragraphs=u['candidate_paragraphs'],
                        ubuntu_sources=u['ubuntu_sources'],ubuntu_upstream_reviewed=False,
                        ubuntu_automated_flag_count=flags.get(md5))
        result.append(item)
        seen.add(md5)
        seen_names.add(name)
        if len(result)==args.limit:break
    with args.output.open('x') as f:json.dump(result,f,ensure_ascii=False,indent=2);f.write('\n')
    print(f'{len(result)} signerade Debian-källutkast')

if __name__=='__main__':main()
