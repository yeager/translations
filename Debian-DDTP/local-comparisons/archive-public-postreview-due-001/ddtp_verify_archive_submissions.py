#!/usr/bin/env python3
"""Verify public Swedish text for the exact submitted archive revisions."""
import json
import subprocess
import sys
import time
from pathlib import Path
from ddtp_human_review import digest
from ddtp_autonomous_intake import write_json

ROOT=Path(__file__).resolve().parent

def main():
    from ddtp_submitted_batch_index import submitted_batch_index
    records, revisions = submitted_batch_index(ROOT)
    entries = {name: dict(row, description_id=records[name]['description_id'], submitted=True)
               for name, row in revisions.items()}
    batch=ROOT/'DDTP-archive-verified-for-publication.json'
    write_json(batch,sorted(entries.values(),key=lambda r:r['popcon_rank']))
    from ddtp_public_check_window import select_window, review_times, publication_times
    from ddtp_verify_public import recent_checks
    from ddtp_completion_audit import records as journal_records
    journal=ROOT/'DDTP-archive-publication-checks.jsonl'
    reviews = (journal_records(ROOT/'DDTP-separate-malin-reviews.jsonl')
               + journal_records(ROOT/'DDTP-additional-reviews.jsonl')
               + journal_records(ROOT/'DDTP-documented-malin-reviews.jsonl')
               + journal_records(ROOT/'DDTP-assistent-ordered-reviews-001.jsonl'))
    submissions = journal_records(ROOT/'DDTP-archive-yeager-submissions.jsonl')
    reviewed_at = review_times(submissions, reviews)
    from ddtp_live_chain_audit import ordered_chains
    from ddtp_verified_completion import receipts
    from ddtp_account_language_pass import load_passes
    _, ordered = ordered_chains(submissions, receipts(ROOT), load_passes(), time.time())
    complete_at = {(key[0], desc, key[2]): stamp
                   for key, (desc, stamp) in ordered.items()}
    window=select_window(list(entries.values()),recent_checks(journal),time.time(),
                         reviewed_at=reviewed_at, published_at=publication_times(submissions, reviews),
                         complete_at=complete_at)
    if not window:
        print('No public checks due',flush=True)
        return
    window_path=ROOT/'DDTP-archive-public-check-window.json'
    write_json(window_path,window)
    subprocess.run([sys.executable,str(ROOT/'ddtp_verify_public.py'),str(window_path),
                    '--output',str(ROOT/'DDTP-archive-publication-checks.jsonl'),
                    '--interval','10'],cwd=ROOT,check=True)

if __name__=='__main__':main()
