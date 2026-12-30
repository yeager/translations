#!/usr/bin/env python3
"""Save source-compared corrections to exact Yeager-owned pending revisions."""
import argparse
import fcntl
import hashlib
import json
import time
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import dc, candidate_sha, sha, append, correct_one
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK

ROOT = Path(__file__).resolve().parent
BATCH = ROOT/'DDTP-header-pending-correction-001.json'
LOG = BATCH.with_suffix('.jsonl')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--submit', action='store_true')
    args = parser.parse_args()
    raw = BATCH.read_bytes()
    qa = json.loads(BATCH.with_name(BATCH.stem+'-alla-granskningar.json').read_text())
    checks = {r['package']:r for r in qa['rows']}
    proofs = {r['package']:r for r in json.loads(
        (ROOT/'DDTP-header-pending-correction-evidence.json').read_text())}
    pre = {r['package']:r for r in json.loads(
        (ROOT/'DDTP-header-pending-preflight.json').read_text())}
    if qa['batch_sha256'] != hashlib.sha256(raw).hexdigest():
        raise ValueError('Stale QA')
    rows = json.loads(raw)
    for row in rows:
        name = row['package']
        q, proof, p = checks[name], proofs[name], pre[name]
        if (not q['all_five_reports_current'] or q['lint_errors']
            or q['candidate_sha256'] != candidate_sha(row)
            or q['source_sha256'] != row['source_sha256']
            or sha(row['original_short'],row['original_long']) != row['source_sha256']
            or proof['candidate_sha256'] != candidate_sha(row)
            or proof['source_sha256'] != row['source_sha256']
            or proof['previous_candidate_sha256'] != row['previous_sha256']
            or proof['method'] != 'local_assistant_source_comparison' or not proof['note']
            or p['owner'] != 'yeager' or not p['source_matches']
            or not p['previous_matches'] or not p['local_previous_matches']
            or p['previous_candidate_sha256'] != row['previous_sha256']
            or issues(row) or structure_issues(row['original_long'],row['candidate_long'])
            or requires_scope_review(row['original_short'],row['original_long'])
            or RISK.search(row['original_short']+' '+row['original_long'])):
            raise ValueError('Invalid evidence: '+name)
    if not args.submit:
        print(len(rows),'local corrections validated; no writes')
        return
    dc._XDG = Path.home()/'.config/ddtp-translate/accounts/yeager'
    client = dc.DDTSSClient('sv')
    if not client.is_logged_in('yeager'):
        raise RuntimeError('Verified Yeager session unavailable')
    for row in rows:
        name = row['package']
        with (ROOT/'.ddtp-archive-yeager-submit.lock').open('a') as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            history = [json.loads(l) for l in LOG.read_text().splitlines()] if LOG.exists() else []
            prior_attempts = [r for r in history if r['package'] == name]
            if any(r['status']=='saved' and r.get('candidate_sha256')==candidate_sha(row)
                   for r in prior_attempts):
                continue
            if prior_attempts:
                raise RuntimeError(name+': reconcile previous attempt before retry')
            records, previous = current_submitted_index(ROOT)
            old = previous.get(name)
            if (not old or candidate_sha(old)!=row['previous_sha256']
                or records[name]['source_sha256']!=row['source_sha256']
                or BATCH.read_bytes()!=raw):
                raise ValueError(name+': local revision changed')
            base = dict(package=name,account='yeager',description_id=records[name]['description_id'],
                        source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row))
            append(LOG,dict(base,status='attempt_started',timestamp=time.time()))
            try:
                result = correct_one(client,'yeager',dict(row,translation_sha256=row['previous_sha256']),
                                     owner_edit=True,expected_owner='yeager')
                append(LOG,dict(result,description_id=base['description_id'],timestamp=time.time()))
            except Exception as exc:
                append(LOG,dict(base,status='needs_check',error=str(exc)[:160],timestamp=time.time()))
                raise
            print('Saved and read back',name,flush=True)
        time.sleep(10)

if __name__ == '__main__':
    main()
