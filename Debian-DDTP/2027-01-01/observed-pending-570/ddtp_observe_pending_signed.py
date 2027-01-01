#!/usr/bin/env python3
"""Bind existing signed-fix pending revisions to live account review markers.

Read-only against DDTSS. Observations establish current markers, not historical
review order or human attestation.
"""
import argparse
import hashlib
import json
import time
from pathlib import Path
from ddtp_queue_correct_worker import dc, candidate_sha, sha
from ddtp_queue_review_corrected import canon, count
from ddtp_send_parallel import verify_description
from ddtp_current_description_index import package_index

ROOT = Path(__file__).resolve().parent

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--batch', required=True)
    parser.add_argument('--output', required=True)
    parser.add_argument('--package', action='append', required=True)
    args = parser.parse_args()
    output = ROOT / (args.output + '.json')
    observations = ROOT / (args.output + '-observations.json')
    if output.exists() or observations.exists():
        raise ValueError('Output already exists')
    raw = (ROOT / args.batch).read_bytes()
    proposals = {r['package']: r for r in json.loads(raw)}
    current = package_index()
    selected = {}
    for name in args.package:
        row = proposals[name]
        inv = ROOT / '.ddtp-signed-qa' / row['release_sha256'] / row['signed_inventory']
        invraw = inv.read_bytes()
        if hashlib.sha256(invraw).hexdigest() != row['signed_inventory_sha256']:
            raise ValueError('Signed inventory changed')
        original = next(r for r in json.loads(invraw) if r['package'] == name)
        if (row['description_md5'] not in current.get(name, set())
            or sha(row['original_short'], row['original_long']) != row['source_sha256']
            or original['source_sha256'] != row['source_sha256']
            or candidate_sha(original) != row['signed_previous_sha256']):
            raise ValueError('Source no longer current: ' + name)
        desc = verify_description(row, delay=8)
        selected[name] = dict(row, description_id=desc)
    markers = {name: [] for name in selected}
    for account in ('malin', 'axel', 'alma'):
        dc._XDG = Path.home() / '.config/ddtp-translate/accounts' / account
        client = dc.DDTSSClient('sv')
        if not client.is_logged_in(account):
            raise RuntimeError(account + ' session unavailable')
        queue = {q['package']: q for q in client.get_package_statuses()['pending_review']}
        for name, row in selected.items():
            q = queue.get(name)
            if not q:
                raise ValueError(name + ': no longer pending')
            time.sleep(8)
            page = client.get_review_page(name)
            fields = (('short_orig','original_short'), ('long_orig','original_long'),
                      ('short_trans','candidate_short'), ('long_trans','candidate_long'))
            if page['owner'] != 'yeager' or any(canon(page[a]) != canon(row[b]) for a,b in fields):
                raise ValueError(name + ': live revision differs')
            markers[name].append(dict(account=account, reviewed_by_you=bool(q['reviewed_by_you']),
                review_count=count(q['note']), observed_at=time.time(), owner=page['owner']))
            print(name, account, q['reviewed_by_you'], flush=True)
            time.sleep(8)
    for name, entries in markers.items():
        counts = {e['review_count'] for e in entries}
        if len(counts) != 1 or sum(e['reviewed_by_you'] for e in entries) > next(iter(counts)):
            raise ValueError(name + ': inconsistent review markers')
    output.write_text(json.dumps(list(selected.values()), ensure_ascii=False, indent=2)+'\n')
    observations.write_text(json.dumps(dict(batch_sha256=hashlib.sha256(output.read_bytes()).hexdigest(),
        source_batch_sha256=hashlib.sha256(raw).hexdigest(), source_batch=args.batch,
        markers=markers, read_only=True), ensure_ascii=False, indent=2)+'\n')

if __name__ == '__main__':
    main()
