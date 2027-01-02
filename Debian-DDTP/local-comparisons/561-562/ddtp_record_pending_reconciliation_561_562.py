#!/usr/bin/env python3
"""Bind a separate review of the exact pending text, without posting a vote."""
import argparse
import hashlib
import json
import time
from pathlib import Path
from ddtp_queue_correct_worker import sha, candidate_sha, append
from ddtp_queue_review_corrected import canon
from ddtp_current_submitted_revisions import current_submitted_index, review_quality_rows
from ddtp_package_flags import blocked_revisions, flag, PATH as FLAG_PATH
from ddtp_verify_signed_publications import text_key
from ddtp_signed_published_sources import signed_pairs
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK

ROOT=Path(__file__).resolve().parent
SNAP=ROOT/'DDTP-pending-reconciliation-561-562.json'
PROOF=ROOT/'malin-independent-pending-561-562.json'
BATCH=ROOT/'DDTP-live-pending-reconciliation-561-562-qa-input.json'
QA=BATCH.with_name(BATCH.stem+'-alla-granskningar.json')
LOG=ROOT/'DDTP-postsave-malin-assistant-checks.jsonl'

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def verified():
    snapshots=json.loads(SNAP.read_text())
    proof=json.loads(PROOF.read_text())
    batch=json.loads(BATCH.read_text())
    qa=json.loads(QA.read_text())
    if (proof.get('batch_sha256') != digest(SNAP)
        or proof.get('reviewer') != 'separate-agent-malin-role'
        or proof.get('signed_source_verified') is not True
        or qa.get('batch_sha256') != digest(BATCH)):
        raise ValueError('Stale review or QA')
    findings={r['package']:r for r in proof['rows']}
    live={r['package']:r for r in snapshots}
    checks={r['package']:r for r in qa['rows']}
    records, saved=current_submitted_index(ROOT)
    signed=signed_pairs()
    blocked=blocked_revisions()
    quality=review_quality_rows(ROOT,{r['package']:r for r in batch})
    result=[]
    for row in batch:
        name=row['package']; f=findings[name]; p=live[name]; q=checks[name]; old=saved[name]
        key=(name,sha(row['original_short'],row['original_long']),candidate_sha(row))
        t=p['live_text']; donor=signed[old['description_md5']]
        if key in blocked:
            events=[json.loads(line) for line in FLAG_PATH.read_text().splitlines()]
            latest=next((e for e in reversed(events) if
                (e.get('package'),e.get('source_sha256'),e.get('candidate_sha256'))==key
                and e.get('stage') in ('manual_hold','source_comparison','source_comparison_resolved')), {})
            if latest.get('stage')!='manual_hold' or latest.get('reason')!='alma: model comparison uncertain or incorrect':
                raise ValueError('Unresolved hold requires further review: '+name)
        if (name not in quality or p.get('status')!='pending_read'
            or time.time()-p['checked_at'] > 86400 or p.get('owner')!='yeager'
            or f.get('verdict')!='equivalent' or not f.get('note')
            or f.get('source_sha256')!=sha(t['short_orig'],t['long_orig'])
            or f.get('candidate_sha256')!=candidate_sha(row)
            or f.get('signed_source_sha256')!=sha(donor['original_short'],donor['original_long'])
            or key[1]!=old['source_sha256'] or key[2]!=candidate_sha(old)
            or text_key(row['original_short'],row['original_long'])!=text_key(t['short_orig'],t['long_orig'])
            or text_key(row['original_short'],row['original_long'])!=text_key(donor['original_short'],donor['original_long'])
            or candidate_sha(row)!=sha(t['short_trans'],t['long_trans'])
            or q.get('source_sha256')!=key[1] or q.get('candidate_sha256')!=key[2]
            or not q.get('all_five_reports_current') or q.get('lint_errors')
            or any(w.get('field')!='short' or w.get('rule') not in
                ('inconsistent-punctuation','inconsistent-capitalization','end-stop-mismatch')
                for w in q.get('lint_warnings',[]))
            or requires_scope_review(row['original_short'],row['original_long'])
            or RISK.search(row['original_short']+' '+row['original_long'])):
            raise ValueError('Pending evidence changed: '+name)
        result.append(dict(package=name,source_sha256=key[1],candidate_sha256=key[2],
            method='assistant_manual_source_comparison',account_session='malin',
            status='equivalent',note=f['note']+' Live wording retained. Short capitalization and punctuation warnings reviewed.',
            proof_sha256=digest(PROOF),qa_sha256=digest(QA),timestamp=time.time()))
    if len(result)!=len(findings) or len(result)!=len(checks):
        raise ValueError('Incomplete review')
    return result

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply',action='store_true')
    args=parser.parse_args()
    rows=verified()
    if args.apply:
        previous=[json.loads(line) for line in LOG.read_text().splitlines()] if LOG.exists() else []
        for r in rows:
            key=(r['package'],r['source_sha256'],r['candidate_sha256'])
            if key in blocked_revisions():
                flag(key[0],'source_comparison_resolved',r['note'],key[1],key[2])
            if not any(all(p.get(k)==r[k] for k in ('package','source_sha256','candidate_sha256','proof_sha256'))
                       for p in previous):
                append(LOG,r)
    print(('Recorded' if args.apply else 'Verified'),len(rows),'local comparisons')

if __name__=='__main__':main()
