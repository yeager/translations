#!/usr/bin/env python3
"""Replace only the four exact held Ubuntu 002 revisions with separately reviewed drafts."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from pathlib import Path

from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_offline_review import ROOT, connect
from ddtp_package_flags import blocked_revisions
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_semantic_hold import semantic_hold
from ddtp_workbench_semantic_stage import source_held

BASE=ROOT/'DDTP-ubuntu-reuse-local-audit-002'
OLD=Path(str(BASE)+'.json')
BATCH=Path(str(BASE)+'-corrected-first10.json')
MANIFEST=Path(str(BASE)+'-corrected-first10-manifest.json')
AUTHOR=Path(str(BASE)+'-corrected-first10-author.json')
QA=Path(str(BASE)+'-corrected-first10-alla-granskningar.json')
REVIEW=ROOT/'malin-independent-ubuntu-reuse-002-corrected-first10.json'

def literal_warning_ok(row, q, author, review):
    """One independently verified literal Perl class, bound to exact hashes."""
    name='libtemplate-plugin-lingua-en-inflect-perl'
    literal='Template::Plugin::Lingua::EN::Inflect'
    warnings=q.get('lint_warnings',[])
    return (row.get('package')==name
        and row.get('source_sha256')=='4f62f46b1e06570c045848ad7add78cf050cda29acf46d0c269edc8b37008557'
        and candidate_sha(row)=='4f5020ed8c40504a69a45200619c0c2e78ee4a56168c3455add53f4d2611d3b7'
        and len(warnings)==1 and warnings[0].get('rule')=='forbidden-term'
        and warnings[0].get('field')=='paragraph-1'
        and warnings[0].get('severity')=='warning'
        and warnings[0].get('message')=="Use 'insticksmodul' instead of the English word 'plugin'"
        and literal in warnings[0].get('context','')
        and literal in row['original_long'] and literal in row['candidate_long']
        and author.get('finding')=='semantically_equivalent'
        and review.get('verdict')=='equivalent'
        and review.get('warning_verdict')=='literal_false_positive'
        and 'literal' in review.get('note','').lower())

def verified_literal_for_qa(row, q):
    """Revalidate the pinned independent proof before accepting a rerun warning."""
    if row.get('package')!='libtemplate-plugin-lingua-en-inflect-perl':
        return False
    batch=ROOT/'DDTP-ubuntu-reuse-local-audit-002-corrected-040-059'
    batch_path=Path(str(batch)+'.json')
    qa_path=Path(str(batch)+'-alla-granskningar.json')
    author=json.loads(Path(str(batch)+'-author.json').read_text())
    review=json.loads((ROOT/'malin-independent-ubuntu-reuse-002-corrected-040-059.json').read_text())
    if (author.get('reviewer')!='assistant-author-semantic-review'
        or review.get('reviewer')!='separate-agent-malin-role'
        or review.get('signed_source_verified') is not True
        or any(p.get('batch_sha256')!=digest(batch_path) or p.get('qa_sha256')!=digest(qa_path)
               for p in (author,review))):
        return False
    a=next((x for x in author['rows'] if x['package']==row['package']),{})
    v=next((x for x in review['rows'] if x['package']==row['package']),{})
    if a.get('source_sha256')!=row['source_sha256'] or v.get('source_sha256')!=row['source_sha256'] or a.get('candidate_sha256')!=candidate_sha(row) or v.get('candidate_sha256')!=candidate_sha(row):
        return False
    return literal_warning_ok(row,q,a,v)

def classify_existing(rows, previous, corrected):
    """Preserve any already advanced exact correction on a resumed run."""
    if any(c not in (previous,corrected) for c,_ in rows):
        raise ValueError('Unexpected alternate revision')
    if any(c==corrected for c,_ in rows):
        if any(c==previous and status not in ('needs_check','superseded') for c,status in rows):
            raise ValueError('Original revision is not held')
        return 'existing'
    if any(c!=previous or status!='needs_check' for c,status in rows):
        raise ValueError('Original revision is not held')
    return 'new'

def configure(stem, review, batch_id='002'):
    """Select a separately reviewed correction without changing the source batch."""
    global BASE, OLD, BATCH, MANIFEST, AUTHOR, QA, REVIEW
    if batch_id not in ('002','003'):
        raise ValueError('Unsupported Ubuntu batch')
    if not re.fullmatch(r'DDTP-ubuntu-reuse-local-audit-'+batch_id+r'-corrected-(?:first10|[0-9]{3}-[0-9]{3}(?:-lint)?)',stem):
        raise ValueError('Invalid correction stem')
    if review.resolve().parent!=ROOT or not re.fullmatch(r'malin-independent-ubuntu-reuse-'+batch_id+r'-[a-z0-9-]+\.json',review.name):
        raise ValueError('Invalid separate review path')
    BASE=ROOT/('DDTP-ubuntu-reuse-local-audit-'+batch_id)
    OLD=Path(str(BASE)+'.json')
    BATCH=ROOT/(stem+'.json')
    MANIFEST=ROOT/(stem+'-manifest.json')
    AUTHOR=ROOT/(stem+'-author.json')
    QA=ROOT/(stem+'-alla-granskningar.json')
    REVIEW=review

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def artifact_fingerprint():
    return tuple(digest(p) for p in (OLD,BATCH,MANIFEST,AUTHOR,QA,REVIEW))

def verified_rows():
    manifest=json.loads(MANIFEST.read_text())
    old={r['package']:r for r in json.loads(OLD.read_text())}
    new={r['package']:r for r in json.loads(BATCH.read_text())}
    qa=json.loads(QA.read_text()); author=json.loads(AUTHOR.read_text()); review=json.loads(REVIEW.read_text())
    if (manifest['source_batch_sha256']!=digest(OLD) or manifest['revised_batch_sha256']!=digest(BATCH)
        or qa['batch_sha256']!=digest(BATCH)
        or any(p.get('batch_sha256')!=digest(BATCH) or p.get('qa_sha256')!=digest(QA)
               or p.get('signed_source_verified') is not True for p in (author,review))
        or author.get('reviewer')!='assistant-author-semantic-review'
        or review.get('reviewer')!='separate-agent-malin-role'):
        raise ValueError('Stale or incorrectly attributed evidence')
    def index(rows):
        out={r['package']:r for r in rows}
        if len(out)!=len(rows): raise ValueError('Duplicate evidence')
        return out
    changes=index(manifest['rows']); checks=index(qa['rows'])
    authors=index(author['rows']); reviews=index(review['rows'])
    if set(changes)!=set(new) or set(new)!=set(checks) or set(new)!=set(authors) or set(new)!=set(reviews):
        raise ValueError('Incomplete evidence')
    blocked=blocked_revisions()
    for name,m in changes.items():
        a,b=old[name],new[name]; q=checks[name]; au=authors[name]; rv=reviews[name]
        s=sha(b['original_short'],b['original_long']); c=candidate_sha(b); prev=candidate_sha(a)
        if (s!=m['source_sha256'] or s!=a['source_sha256'] or s!=b['source_sha256']
            or (a['original_short'],a['original_long'],a['description_md5'])!=
               (b['original_short'],b['original_long'],b['description_md5'])
            or prev!=m['original_candidate_sha256'] or c!=m['revised_candidate_sha256']
            or q.get('source_sha256')!=s or q.get('candidate_sha256')!=c
            or not q.get('all_five_reports_current') or q.get('lint_errors')
            or (q.get('lint_warnings') and not literal_warning_ok(b,q,au,rv))
            or any(x.get('source_sha256')!=s or x.get('candidate_sha256')!=c for x in (au,rv))
            or au.get('finding')!='semantically_equivalent' or rv.get('verdict')!='equivalent'
            or (name,s,prev) not in blocked or (c!=prev and (name,s,c) in blocked)
            or requires_scope_review(b['original_short'],b['original_long'])
            or RISK.search(b['original_short']+' '+b['original_long'])
            or structure_issues(b['original_long'],b['candidate_long'])
            or source_held(b) or semantic_hold(b)):
            raise ValueError('Invalid correction evidence: '+name)
        validate(dict(b,language_checked=True))  # format validation only
        if c==prev:
            print('Held unchanged candidate: '+name,file=sys.stderr)
            continue
        yield a,b

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--batch-id',choices=['002','003'],default='002')
    parser.add_argument('--stem',default=BATCH.stem)
    parser.add_argument('--review',type=Path,default=REVIEW)
    parser.add_argument('--apply',action='store_true');args=parser.parse_args()
    configure(args.stem,args.review.resolve(),args.batch_id)
    verify_indexes()
    release=digest(INDEX/'InRelease')
    fingerprint=artifact_fingerprint()
    pairs=list(verified_rows())
    wanted={(b['package'],b['description_md5']):b for _,b in pairs}
    signed=set()
    for filename in ('Translation-en.xz','Translation-contrib-en.xz'):
        for md5,name,lines in descriptions(INDEX/filename):
            r=wanted.get((name,md5))
            if r and lines and lines[0].startswith('Description-en: '):
                if (lines[0].split(': ',1)[1],'\n'.join(lines[1:]))==(r['original_short'],r['original_long']):
                    signed.add((name,md5))
    db=connect(); count=0; absent=0; existing=0
    try:
        db.execute('BEGIN IMMEDIATE')
        for a,b in pairs:
            name,s,prev,c=b['package'],b['source_sha256'],candidate_sha(a),candidate_sha(b)
            if (name,b['description_md5']) not in signed or b.get('signed_release_sha256')!=release:
                raise ValueError('Signed source changed: '+name)
            rows=db.execute('SELECT candidate,status FROM jobs WHERE package=? AND source=?',(name,s)).fetchall()
            if classify_existing(rows,prev,c)=='existing':
                existing+=1
                continue
            if not rows:
                # The original may have been excluded due to lint warnings.
                oldqa=json.loads(Path(str(BASE)+'-alla-granskningar.json').read_text())
                if oldqa['batch_sha256']!=digest(OLD):
                    raise ValueError('Stale original QA')
                q=next(r for r in oldqa['rows'] if r['package']==name)
                if q.get('source_sha256')!=s or q.get('candidate_sha256')!=prev or not q.get('lint_warnings'):
                    raise ValueError('Missing original without warning evidence: '+name)
                absent+=1
            if args.apply:
                evidence=dict(qa_report=str(QA),qa_report_sha256=digest(QA),
                    batch_sha256=digest(BATCH),author_report_sha256=digest(AUTHOR),
                    separate_review_sha256=digest(REVIEW),manifest_sha256=digest(MANIFEST),
                    previous_candidate_sha256=prev,semantic_review='separately compared locally',
                    provenance='Ubuntu corrected; separate local agent comparison; no account approval')
                item=dict(b,language_checked=False,second_pass_checked=False,advisory_only=True)
                db.execute('INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,?,?)',
                    (name,s,c,b['popcon_rank'],release,json.dumps(item,ensure_ascii=False),'qa_pending',json.dumps(evidence)))
            count+=1
        if artifact_fingerprint()!=fingerprint:
            raise ValueError('Correction evidence changed during intake')
        db.commit() if args.apply else db.rollback()
    except Exception:
        db.rollback();raise
    finally:db.close()
    print(json.dumps(dict(mode='applied' if args.apply else 'dry_run',eligible=count,
                          already_present=existing,original_not_queued_due_to_warning=absent,live_writes=False)))

if __name__=='__main__':main()
