#!/usr/bin/env python3
"""Bind pending readbacks to exact signed QA corrections without approving."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_queue_review_corrected import canon

ROOT=Path(__file__).resolve().parent
NOTES={
 'libkf5newstuff5':'The pending text describes downloading and sharing additional application data, as in the source.',
 'libkf5parts5':'The pending text describes a document-oriented plugin system and advanced user-interface components.',
 'libkf5notifyconfig5':'The pending text preserves KNotify configuration and classes representing event configuration.',
 'libkf5notifications5':'The pending text preserves notification, feedback and persistent events without adding a package-contents claim.',
}

def main():
    reads={r['package']:r for r in json.loads((ROOT/'DDTP-signed-qa-pending-read-026.json').read_text())}
    proposals={r['package']:r for n in ('023','025')
        for r in json.loads((ROOT/f'DDTP-signed-qa-fixes-{n}.json').read_text())}
    for number,(name,note) in enumerate(NOTES.items(),5):
        row,read=proposals[name],reads[name]
        if (read['state']!='proposed_pending' or not read['source_matches']
            or read['source_sha256']!=sha(row['original_short'],row['original_long'])
            or read['proposed_sha256']!=candidate_sha(row)
            or read['signed_previous_sha256']!=row['signed_previous_sha256']
            or canon(read['live_short'])!=canon(row['candidate_short'])
            or canon(read['live_long'])!=canon(row['candidate_long'])):
            raise ValueError('Pending revision differs: '+name)
        stem=ROOT/f'DDTP-signed-qa-live-readback-{number:03}'
        snapshot=stem.with_suffix('.json')
        snapshot.write_text(json.dumps([row],ensure_ascii=False,indent=2)+'\n')
        subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(snapshot)],
                       cwd=ROOT,check=True)
        report=json.loads(stem.with_name(stem.name+'-alla-granskningar.json').read_text())
        if not report['rows'][0]['all_five_reports_current'] or report['rows'][0]['lint_errors']:
            raise ValueError('QA failed: '+name)
        receipt=dict(package=name,state='pending_source_equivalent',description_id=None,
            source_sha256=row['source_sha256'],previous_sha256=row['signed_previous_sha256'],
            live_candidate_sha256=candidate_sha(row),snapshot_sha256=hashlib.sha256(snapshot.read_bytes()).hexdigest(),
            pending_read_sha256=hashlib.sha256((ROOT/'DDTP-signed-qa-pending-read-026.json').read_bytes()).hexdigest(),
            checked_at=read['checked_at'],assessment=note+' No approval or publication is asserted.',
            owner=read['owner'])
        # The pending read does not contain a description ID. Keep that uncertainty
        # explicit rather than manufacturing an ID for the triage importer.
        stem.with_name(stem.name+'-receipt.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
        print(name,'pending source comparison recorded',flush=True)

if __name__=='__main__':main()
