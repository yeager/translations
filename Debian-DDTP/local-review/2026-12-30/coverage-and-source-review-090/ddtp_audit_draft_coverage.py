#!/usr/bin/env python3
"""Compare locally recorded draft identifiers with the signed Forky index."""
import csv
import hashlib
import json
import re
from pathlib import Path
from ddtp_build_debian_fallback import INDEX, ROOT, descriptions, verify_indexes
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK

PATTERNS = {
    'draft': ('DDTP-popcon-batch-*-utkast.json', 'DDTP-debian-fallback-*-utkast.json'),
    'ready': ('DDTP-batch-*-ready.json',),
    'staged': ('DDTP-archive-yeager-reviewed-[0-9][0-9][0-9].json',),
}

def classify(unpublished, groups):
    """Return mutually exclusive identifier counts, highest local stage first."""
    remaining=set(unpublished)
    counts={}
    for stage in ('staged','ready','draft'):
        matched=remaining & groups[stage]
        counts[stage]=len(matched)
        remaining-=matched
    return counts, remaining

def main():
    verify_indexes()
    published={md for md,_,_ in descriptions(INDEX/'Translation-sv.bz2')}
    sources={}
    for file in ('Translation-en.xz','Translation-contrib-en.xz'):
        for md,name,lines in descriptions(INDEX/file):
            sources.setdefault(md,[]).append((name,lines))
    groups={}
    for stage,patterns in PATTERNS.items():
        ids=set()
        for pattern in patterns:
            for path in ROOT.glob(pattern):
                for row in json.loads(path.read_text()):
                    if row.get('description_md5'):
                        ids.add(row['description_md5'])
        groups[stage]=ids
    need=set(sources)-published
    counts,missing=classify(need,groups)
    with (ROOT/'.ddtp-current-popcon.tsv').open() as f:
        ranks={r['paket']:int(r['popcon_rank']) for r in csv.DictReader(f,delimiter='\t')}
    uncovered=[]
    for md in missing:
        name,lines=min(sources[md],key=lambda x:(ranks.get(x[0],10**9),x[0]))
        short=lines[0].removeprefix('Description-en: ')
        long='\n'.join(lines[1:])
        normalized=re.sub(r'\s+',' ',short+' '+long)
        held=requires_scope_review(short,long) or bool(RISK.search(normalized))
        uncovered.append(dict(description_md5=md,package=name,popcon_rank=ranks.get(name),
                              scope_check_required=held))
    uncovered.sort(key=lambda r:(r['popcon_rank'] or 10**9,r['package']))
    report=dict(release_sha256=hashlib.sha256((INDEX/'InRelease').read_bytes()).hexdigest(),
                signed_unique_descriptions=len(sources),published=len(set(sources)&published),
                unpublished=len(need),local_identifier_stages=counts,
                without_local_identifier=len(missing),uncovered=uncovered,
                limitation='Local identifier presence does not establish semantic quality, live submission, review, or publication.')
    tmp=ROOT/'DDTP-draft-coverage.tmp'
    tmp.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    tmp.replace(ROOT/'DDTP-draft-coverage.json')
    print(json.dumps({k:v for k,v in report.items() if k!='uncovered'}))

if __name__=='__main__':
    main()
