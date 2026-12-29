#!/usr/bin/env python3
"""Find exact paragraph reuse in signed Debian Swedish translations.

Produces advisory proposals only. No live state or review is attested.
"""
import argparse
import collections
import hashlib
import json
import re
from pathlib import Path
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_queue_correct_worker import sha
from ddtp_signed_published_sources import signed_pairs
from ddtp_surface_language import issues

def norm(s):
    return ' '.join(s.split())

def paragraphs(s):
    return [norm(p) for p in re.split(r'\n[ \t]*\.[ \t]*\n',s.strip())]

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    pairs=signed_pairs()
    short_mem=collections.defaultdict(set)
    long_mem=collections.defaultdict(set)
    for r in pairs.values():
        en=r['original_short']+' '+r['original_long']
        if requires_scope_review(r['original_short'],r['original_long']) or RISK.search(en):
            continue
        short_mem[norm(r['original_short'])].add(norm(r['candidate_short']))
        en_parts,sv_parts=paragraphs(r['original_long']),paragraphs(r['candidate_long'])
        if len(en_parts)==len(sv_parts):
            for source,target in zip(en_parts,sv_parts):
                if source and target:
                    long_mem[source].add(target)
    candidates={}
    for path in sorted(Path('.').glob('DDTP-popcon*live-preflight.jsonl')):
        for line in path.open():
            r=json.loads(line)
            if r.get('status')!='language_review' or r.get('description_md5') in pairs:
                continue
            en_short,en_long=r.get('original_short',''),r.get('original_long','')
            if not en_short or not en_long or sha(en_short,en_long)!=r.get('source_sha256'):
                continue
            if requires_scope_review(en_short,en_long) or RISK.search(en_short+' '+en_long):
                continue
            key=(r['package'],r['source_sha256'])
            if key in candidates:continue
            summary=short_mem.get(norm(en_short),set())
            parts=[long_mem.get(p,set()) for p in paragraphs(en_long)]
            if len(summary)!=1 or not parts or any(len(p)!=1 for p in parts):
                continue
            row=dict(r,candidate_short=next(iter(summary)),
                candidate_long='\n .\n'.join(' '+next(iter(p)) for p in parts),
                advisory_only=True,language_checked=False,second_pass_checked=False,
                live_source_checked=False,provenance='exact paragraphs from signed Debian indexes',
                preflight_file=path.name)
            if not issues(row):candidates[key]=row
    rows=sorted(candidates.values(),key=lambda r:(r.get('popcon_rank') or 2147483647,r['package']))
    with args.output.open('x') as out:
        for r in rows:out.write(json.dumps(r,ensure_ascii=False)+'\n')
    print(f'{len(rows)} exact-reuse proposals from {len(pairs)} signed pairs')

if __name__=='__main__':main()
