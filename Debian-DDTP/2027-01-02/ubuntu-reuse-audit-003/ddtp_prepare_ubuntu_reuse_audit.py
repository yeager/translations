#!/usr/bin/env python3
"""Prepare a distinct local Ubuntu-derived QA sample without changing the queue."""
import argparse
import collections
import hashlib
import json
import re
import sqlite3
import textwrap
from pathlib import Path

from ddtp_build_debian_fallback import INDEX, descriptions
from ddtp_content_scope import requires_scope_review
from ddtp_current_description_index import package_index
from ddtp_local_translate import RISK
from ddtp_offline_review import ROOT, SPOOL, used_revisions, triage_accepted
from ddtp_offline_ubuntu_candidates import CACHE, MANIFEST, file_sha
from ddtp_queue_correct_worker import sha
from ddtp_signed_paragraph_memory import apply as apply_memory, build as build_memory
from ddtp_signed_short_memory import apply as apply_short, build as build_short
from ddtp_source_identity import source_identity
from ddtp_structure_gate import source_list_markers, structure_issues
from ddtp_offline_review import source_held

def prepare(limit, exclude_batches=()):
    manifest = json.loads(MANIFEST.read_text())
    release = file_sha(INDEX / 'InRelease')
    if manifest['release_sha256'] != release or manifest['cache_sha256'] != file_sha(CACHE):
        raise ValueError('Stale Ubuntu cache')
    current = package_index()
    signed = {md5 for md5, _, _ in descriptions(INDEX / 'Translation-sv.bz2')}
    with sqlite3.connect((SPOOL/'queue.sqlite3').resolve().as_uri()+'?mode=ro', uri=True) as db:
        used = used_revisions(db, release)
    # Include held and warning-excluded rows, which may never enter the queue.
    for batch in exclude_batches:
        for row in json.loads(batch.read_text()):
            used.add((row['package'], row['source_sha256']))
            identity=source_identity(row)
            if identity:used.add((row['package'], identity))
    memory, shorts = build_memory(verify=False), build_short()
    counts = collections.Counter()
    with CACHE.open() as stream:
        cached = [json.loads(line) for line in stream if line.strip()]
    candidates, seen = {}, set()
    for r in sorted(cached, key=lambda x:(int(x.get('popcon_rank') or 2147483647),x['package'])):
        n, source = r['package'], r['source_sha256']
        identity = source_identity(r)
        short, long = r['original_short'], r['original_long']
        if r['description_md5'] not in current.get(n, set()): reason='not_current'
        elif (n, source) in used or (identity and (n, identity) in used): reason='used'
        elif r['description_md5'] in signed: reason='signed_present'
        elif not r.get('ubuntu_short') or not r.get('ubuntu_paragraphs'): reason='missing'
        elif sha(short,long)!=source: reason='hash'
        elif requires_scope_review(short,long) or RISK.search(short+' '+long): reason='scope'
        elif source_list_markers(long): reason='list'
        elif len(r['ubuntu_paragraphs']) != len(re.split(r'\n[ \t]*\.[ \t]*\n',long.strip())): reason='paragraph_count'
        else:
            target='\n .\n'.join(textwrap.fill(p.strip(),79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in r['ubuntu_paragraphs'])
            item={k:r[k] for k in ('package','description_md5','description_id','source_sha256','original_short','original_long')}
            item.update(popcon_rank=int(r.get('popcon_rank') or 2147483647),candidate_short=r['ubuntu_short'],
                candidate_long=target,ubuntu_sources=r.get('ubuntu_sources',[]),
                live_source_checked=False,language_checked=False,second_pass_checked=False,
                advisory_only=True,provenance='Ubuntu translation; exact signed Debian source; semantic review pending',
                draft_variant='ubuntu',signed_release_sha256=release)
            item=apply_short(apply_memory(item,memory),shorts)
            if structure_issues(long,item['candidate_long']): reason='structure'
            elif not triage_accepted(item) or source_held(item): reason='triage_or_hold'
            elif n in candidates or (identity and identity in seen): reason='duplicate'
            else:
                candidates[n]=item
                if identity: seen.add(identity)
                reason='eligible'
        counts[reason]+=1
    selected=dict(list(candidates.items())[:limit])
    matched=set()
    for filename in ('Translation-en.xz','Translation-contrib-en.xz'):
        for md5,name,lines in descriptions(INDEX/filename):
            if name in selected and lines and lines[0].startswith('Description-en: '):
                item=selected[name]
                if md5==item['description_md5'] and (lines[0].split(': ',1)[1],'\n'.join(lines[1:]))==(item['original_short'],item['original_long']):
                    matched.add(name)
    return [r for n,r in selected.items() if n in matched], counts, manifest

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--limit',type=int,default=50)
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--exclude-batch',type=Path,action='append',default=[])
    args=parser.parse_args()
    if not 1<=args.limit<=500 or args.output.exists(): parser.error('limit must be 1..500 and output must be new')
    rows,counts,manifest=prepare(args.limit,args.exclude_batch)
    raw=(json.dumps(rows,ensure_ascii=False,indent=2)+'\n').encode()
    with args.output.open('xb') as f:f.write(raw)
    report=dict(batch_sha256=hashlib.sha256(raw).hexdigest(),selected=len(rows),release_sha256=manifest['release_sha256'],
                cache_sha256=manifest['cache_sha256'],export_sha256=manifest['export_sha256'],
                first_exclusion_counts=dict(counts),status='local advisory; semantic review pending',live_writes=False)
    args.output.with_name(args.output.stem+'-selection.json').write_text(json.dumps(report,indent=2)+'\n')
    print(report)

if __name__=='__main__':main()
