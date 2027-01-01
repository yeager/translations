#!/usr/bin/env python3
"""Export live-verified Yeager submissions for separate Malin review."""
import argparse
import fcntl
import json
import time
from pathlib import Path
from ddtp_autonomous_intake import packet_hash, render_packet
from ddtp_queue_correct_worker import dc,sha
from ddtp_send_parallel import normalized,append

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--verified-journal',action='store_true',
                    help='Use the exact hash-bound snapshot verified at save time')
parser.add_argument('--batch',type=Path,help='Limit journal export to one submitted archive batch')
parser.add_argument('--package',help='Limit export to one verified package in that batch')
args=parser.parse_args()
root=Path(__file__).resolve().parent
if bool(args.batch) != bool(args.package) or (args.batch and not args.verified_journal):
    parser.error('Incremental export requires --batch, --package and --verified-journal')
# The periodic exporter and the submit supervisor may run concurrently.
export_lock=(root/'.ddtp-archive-review-export.lock').open('a')
fcntl.flock(export_lock,fcntl.LOCK_EX)
state=root/'.ddtp-live-review-malin'
from ddtp_submitted_batch_index import submitted_batch_index
if args.batch:
    import re
    path=args.batch.resolve()
    if path.parent!=root or not re.fullmatch(r'DDTP-archive-yeager-reviewed-\d{3,6}\.json',path.name):
        parser.error('Invalid archive batch')
    records={}
    journal_path=root/'DDTP-archive-yeager-submissions.jsonl'
    for line in journal_path.read_text().split('\n')[:-1]:
        r=json.loads(line)
        if r.get('package')==args.package and r.get('status')=='saved_verified':
            records[args.package]=r
    if not records:
        raise ValueError('Verified submission missing')
    record=records[args.package]
    matches=[r for r in json.loads(path.read_text())
             if r.get('package')==args.package
             and r.get('source_sha256')==record.get('source_sha256')
             and sha(r['candidate_short'],r['candidate_long'])==record.get('candidate_sha256')]
    if len(matches)!=1:
        raise ValueError('Exact submitted batch revision missing or ambiguous')
    batch={args.package:matches[0]}
else:
    records, batch = submitted_batch_index(root)
client=dc.DDTSSClient('sv')
rows=[]
journal=state/'archive-saved.jsonl'
known={r['package']:r for r in map(json.loads,journal.read_text().splitlines())} if journal.exists() else {}
for name,record in records.items():
    if name in known:continue
    r=batch[name]
    if args.verified_journal:
        if (sha(r['original_short'],r['original_long'])!=record['source_sha256']
            or sha(r['candidate_short'],r['candidate_long'])!=record['candidate_sha256']):
            raise ValueError(name+': journal snapshot mismatch')
        page=dict(short_orig=r['original_short'],long_orig=r['original_long'],
                  short_trans=r['candidate_short'],long_trans=r['candidate_long'])
    else:
        page=client.get_review_page(name)
        time.sleep(10)
        if (page['owner']!='yeager' or sha(page['short_orig'],page['long_orig'])!=r['source_sha256']
            or normalized(page['short_trans'])!=normalized(r['candidate_short'])
            or normalized(page['long_trans'])!=normalized(r['candidate_long'])):
            print(name,'revision changed; skipped');continue
    row=dict(package=name,popcon_rank=r['popcon_rank'],description_id=record['description_id'],
             source_sha256=r['source_sha256'],original_short=page['short_orig'],
             original_long=page['long_orig'],candidate_short=page['short_trans'],
             candidate_long=page['long_trans'],review_stage='malin',
             candidate_sha256=sha(page['short_trans'],page['long_trans']))
    rows.append(row)
if rows:
    packet=dict(rows=rows,packet_sha256=packet_hash(rows))
    out=state/packet['packet_sha256']
    render_packet(packet,out.with_suffix('.html'))
    for r in rows:
        append(journal,dict(package=r['package'],status='saved',source_sha256=r['source_sha256'],
                            candidate_sha256=r['candidate_sha256'],packet_sha256=packet['packet_sha256']))
    print('Review packet',out.with_suffix('.html'),len(rows))
