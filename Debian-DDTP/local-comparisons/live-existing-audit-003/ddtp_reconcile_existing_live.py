#!/usr/bin/env python3
"""Reconcile source-compared live Swedish snapshots against signed indexes.

This records local evidence only. It never submits or approves DDTSS work.
"""
import argparse
import hashlib
import json
import time
from pathlib import Path
from ddtp_offline_review import connect
from ddtp_offline_live_lookup import signed_swedish
from ddtp_verify_signed_publications import text_key

ROOT = Path(__file__).resolve().parent
AUDITS = ('DDTP-live-existing-audit-001.json', 'DDTP-live-existing-audit-002.json',
          'DDTP-live-existing-audit-003.json')
# The source comparison identified a wording issue for python3-cycler.
CORRECTION_REQUIRED = {'python3-cycler'}

def classify(item, audit, translations):
    if (item['source_sha256'] != audit['source_sha256']
        or item['original_short'] != audit['original_short']
        or item['original_long'] != audit['original_long']):
        return None
    md5 = hashlib.md5((item['original_short']+'\n'+item['original_long']+'\n').encode()).hexdigest()
    if md5 != item['description_md5']:
        return None
    live = text_key(audit['live_short'], audit['live_long'])
    signed = translations.get(md5, set())
    if live in signed:
        return 'signed_present'
    if signed:
        return 'needs_check'
    return 'existing_live_reviewed'

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    audits = {}
    for filename in AUDITS:
        path = ROOT/filename
        for row in json.loads(path.read_text()):
            if row['package'] not in CORRECTION_REQUIRED:
                audits[(row['package'],row['source_sha256'])] = (row,filename)
    translations = signed_swedish()
    release = hashlib.sha256((ROOT/'.ddtp-debian-index/InRelease').read_bytes()).hexdigest()
    db = connect()
    counts = {}
    with db:
        for (package,source),(audit,filename) in audits.items():
            rows = db.execute("""SELECT candidate,item,evidence FROM jobs
                WHERE package=? AND source=? AND status IN
                ('needs_check','manual_required','existing_live_reviewed')""",(package,source)).fetchall()
            for candidate,raw,previous in rows:
                item = json.loads(raw)
                old = json.loads(previous or '{}')
                if old.get('existing_translation_check',{}).get('description_id') != audit['description_id']:
                    continue
                status = classify(item,audit,translations)
                if status is None:
                    continue
                counts[status] = counts.get(status,0)+1
                if args.apply:
                    evidence = dict(old,existing_live_audit=dict(
                        file=filename,description_id=audit['description_id'],
                        checked_at=audit['checked_at'],review_note=audit['review_note'],
                        live_short=audit['live_short'],live_long=audit['live_long'],
                        signed_release_sha256=release,
                        signed_exact=(status=='signed_present'),
                        independent_approval=False),
                        reconciled_at=time.time())
                    db.execute("""UPDATE jobs SET status=?,evidence=?,retry=0
                        WHERE package=? AND source=? AND candidate=?
                        AND status IN ('needs_check','manual_required','existing_live_reviewed')""",
                        (status,json.dumps(evidence,ensure_ascii=False),package,source,candidate))
    db.close()
    print(json.dumps(counts,sort_keys=True))

if __name__ == '__main__':
    main()
