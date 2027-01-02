#!/usr/bin/env python3
"""Collect exact, read-back verified public correction evidence for archival."""
import hashlib
import json
from pathlib import Path

from ddtp_public_correction_queue import artifacts, receipt_state
from ddtp_queue_correct_worker import candidate_sha, sha


def evidence_files(entry, root):
    """Return only files bound to the same reviewed revision and save receipt."""
    batch, comparison, observations, receipt = artifacts(entry)
    if batch.parent != root:
        raise ValueError('Unexpected workspace')
    if receipt_state(receipt, entry) != 'saved_verified':
        return []
    raw = batch.read_bytes()
    row, = json.loads(raw)
    qa_path = batch.with_name(batch.stem + '-alla-granskningar.json')
    qa = json.loads(qa_path.read_text())
    review = json.loads(comparison.read_text())
    finding, = review['rows']
    source = sha(row['original_short'], row['original_long'])
    candidate = candidate_sha(row)
    if (source != row['source_sha256']
        or qa.get('batch_sha256') != hashlib.sha256(raw).hexdigest()
        or qa.get('all_five_reports_current') != 1 or qa.get('lint_errors')
        or review.get('input_sha256') != qa['batch_sha256']
        or review.get('signed_source_verified') is False
        or review.get('observation_sha256') != hashlib.sha256(observations.read_bytes()).hexdigest()
        or row.get('public_observation_sha256') != review['observation_sha256']
        or finding.get('package') != row['package']
        or finding.get('source_sha256') != source
        or finding.get('candidate_sha256') != candidate
        or finding.get('finding') != 'semantically_equivalent'):
        raise ValueError('Correction evidence mismatch')
    files = [batch, comparison, observations, receipt, qa_path]
    for suffix in ('-l10n-lint.json', '-terminologi.sources.json',
                   '-terminologi.jsonl', '.sprakcheck.jsonl', '-form-diagnostic.json'):
        path = batch.with_name(batch.stem + suffix)
        if path.is_file():
            files.append(path)
    return files


def manifest(files):
    return ''.join(hashlib.sha256(p.read_bytes()).hexdigest() + '  ' + p.name + '\n'
                   for p in sorted(files, key=lambda p: p.name))
