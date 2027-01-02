#!/usr/bin/env python3
"""Collect signed-correction saves with exact local review and receipt evidence."""
import hashlib
import json

from ddtp_archive_public_correction_evidence import manifest
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_submit_signed_corrections import verify_signed_present_comparison


def signed_snapshots(root):
    log = root / 'DDTP-signed-force-submissions.jsonl'
    if not log.exists():
        return
    records = [json.loads(line) for line in log.read_text().splitlines() if line.strip()]
    for batch in sorted(root.glob('DDTP-signed-qa-fixes-???.json')):
        semantic = batch.with_name(batch.stem + '-semantic.json')
        if not semantic.exists():
            continue
        rows = json.loads(batch.read_text())
        qa_path = batch.with_name(batch.stem + '-alla-granskningar.json')
        qa = json.loads(qa_path.read_text())
        if qa.get('batch_sha256') != hashlib.sha256(batch.read_bytes()).hexdigest():
            continue
        checks = {r['package']: r for r in qa['rows']}
        receipts = []
        for row in rows:
            identity = (row['package'], row['source_sha256'], candidate_sha(row))
            matching = [r for r in records if
                (r.get('package'), r.get('source_sha256'), r.get('candidate_sha256')) == identity
                and r.get('account') == 'yeager']
            if not matching or matching[-1].get('status') != 'saved_verified':
                continue
            if not {'attempt_started', 'fetched', 'saved_verified'} <= {r.get('status') for r in matching}:
                continue
            q = checks[row['package']]
            if (sha(row['original_short'], row['original_long']) != identity[1]
                or (q.get('source_sha256'), q.get('candidate_sha256')) != identity[1:]
                or not q.get('all_five_reports_current') or q.get('lint_errors')):
                continue
            try:
                verify_signed_present_comparison(row, batch)
            except (ValueError, KeyError):
                continue
            receipts.extend(matching)
        if not receipts:
            continue
        files = [batch, semantic, qa_path]
        for suffix in ('-l10n-lint.json', '-terminologi.sources.json',
                       '-terminologi.jsonl', '.sprakcheck.jsonl', '-public-proof.json'):
            path = batch.with_name(batch.stem + suffix)
            if path.exists():
                files.append(path)
        yield batch.stem, files, receipts
