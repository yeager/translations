#!/usr/bin/env python3
"""Read-only inventory of exact signed-source fallback drafts before semantic review."""
import collections
import hashlib
import json
import re
import sqlite3
import textwrap
from pathlib import Path

from ddtp_build_debian_fallback import ROOT, INDEX, descriptions, verify_indexes
from ddtp_current_description_index import package_index
from ddtp_offline_fallback import signed_rows
from ddtp_offline_review import used_revisions, source_identity
from ddtp_advisory_triage import triage
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_structure_gate import structure_issues


def audit():
    verify_indexes()
    release = hashlib.sha256((INDEX/'InRelease').read_bytes()).hexdigest()
    current = package_index()
    signed = {md5 for md5,_,_ in descriptions(INDEX/'Translation-sv.bz2')}
    with sqlite3.connect((ROOT/'.ddtp-offline-review/queue.sqlite3').as_uri()+'?mode=ro',
                         uri=True) as db:
        used = used_revisions(db, release)
        statuses = dict(db.execute('SELECT status,count(*) FROM jobs GROUP BY status'))
    counts = collections.Counter()
    for r in signed_rows(ROOT):
        name,source = r['package'],r['source_sha256']
        short,long = r['original_short'],r['original_long']
        if r['description_md5'] not in current.get(name,set()):
            state = 'not_current'
        elif (name,source) in used or (name,source_identity(r)) in used:
            state = 'already_used'
        elif r['description_md5'] in signed:
            state = 'signed_present'
        elif requires_scope_review(short,long) or RISK.search(short+' '+long):
            state = 'scope_held'
        else:
            target = '\n .\n'.join(textwrap.fill(p.strip(),79,initial_indent=' ',
                subsequent_indent=' ',break_long_words=False,break_on_hyphens=False)
                for p in r['local_paragraphs'])
            item = dict(r,candidate_short=r['local_short'],candidate_long=target)
            if structure_issues(long,target):
                state = 'structure_held'
            elif triage(item)['issues']:
                state = 'triage_held'
            else:
                state = 'passes_pre_memory_gates'
        counts[state] += 1
    return dict(release_sha256=release, fallback=dict(counts), queue_status=statuses,
                scope='Read-only exact signed-source fallback inventory. Raw triage only, before memory migrations, recorded exceptions, semantic review, QA and live checks.')


if __name__ == '__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
