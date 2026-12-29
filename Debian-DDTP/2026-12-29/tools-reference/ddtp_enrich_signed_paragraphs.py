#!/usr/bin/env python3
"""Propose exact signed Swedish paragraph replacements in local drafts.

This is advisory. The ordinary semantic and live-source gates still apply.
"""
import argparse
import collections
import json
from pathlib import Path
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_signed_published_sources import signed_pairs
from ddtp_signed_translation_memory import paragraphs,norm
from ddtp_workbench_semantic_stage import candidates,draft
from ddtp_surface_language import issues
from ddtp_signed_paragraph_overrides_001 import SHORT, PARAGRAPHS
from ddtp_signed_paragraph_overrides_002 import SHORT as SHORT_002, PARAGRAPHS as PARAGRAPHS_002

SHORT = {**SHORT, **SHORT_002}
PARAGRAPHS = {**PARAGRAPHS, **PARAGRAPHS_002}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--limit',type=int,default=500)
    args=parser.parse_args()
    if not 1<=args.limit<=500:parser.error('limit must be 1..500')
    if args.output.exists():parser.error('output already exists')
    exported=set()
    for path in Path('.').glob('DDTP-review-workbench-signed-paragraphs-*.json'):
        for row in json.loads(path.read_text()):
            exported.add((row.get('package'),row.get('source_sha256')))
    memory=collections.defaultdict(set)
    for r in signed_pairs().values():
        en=r['original_short']+' '+r['original_long']
        if requires_scope_review(r['original_short'],r['original_long']) or RISK.search(en):
            continue
        a,b=paragraphs(r['original_long']),paragraphs(r['candidate_long'])
        if len(a)==len(b):
            for source,target in zip(a,b):
                if source and target:memory[source].add(target)
    result=[]
    matched=0
    for row,origin in candidates():
        if (row['package'],row['source_sha256']) in exported:
            continue
        a,b=paragraphs(row['original_long']),paragraphs(row['candidate_long'])
        if len(a)!=len(b):continue
        updated=list(b); count=0
        for i,source in enumerate(a):
            choices=memory.get(source,set())
            if len(choices)==1:
                target=next(iter(choices))
                if target!=b[i]:
                    updated[i]=target;count+=1
        if not count:continue
        matched+=1
        proposal={k:row[k] for k in ('package','popcon_rank','description_md5','description_id',
                                     'source_sha256','original_short','original_long')}
        proposal.update(status='language_review',live_source_checked=True,language_checked=False,
            second_pass_checked=False,local_short=row['candidate_short'],local_paragraphs=updated,
            signed_paragraph_matches=count,prior_origin=origin,
            provenance='Exact English paragraph matches in signed Debian Swedish index; prior live preflight.')
        name=proposal['package']
        if name in SHORT:
            proposal['local_short']=SHORT[name]
            if name in PARAGRAPHS:
                proposal['local_paragraphs']=PARAGRAPHS[name]
            proposal['correction_note']='Assistant compared Swedish wording against the English source.'
        item=draft(proposal)
        if item and not issues(item):result.append(proposal)
    result.sort(key=lambda r:(r.get('popcon_rank') or 2147483647,r['package']))
    with args.output.open('x') as out:
        json.dump(result[:args.limit],out,ensure_ascii=False,indent=2);out.write('\n')
    print(f'{matched} drafts with changed exact matches; {len(result)} passed structural gates; '
          f'{min(len(result),args.limit)} exported')

if __name__=='__main__':main()
