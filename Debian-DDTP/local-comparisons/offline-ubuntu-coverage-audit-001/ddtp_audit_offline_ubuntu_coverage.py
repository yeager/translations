#!/usr/bin/env python3
"""Read-only census of exact cached Ubuntu drafts through offline prepare gates.

This audits the Ubuntu cache by itself. Offline prepare also considers live,
signed-memory, local fallback and historical drafts, then chooses one revision
per package under a per-run limit. A pass here is eligible for selection, not
an assertion of semantic quality or a DDTSS action.
"""

import argparse
import collections
import datetime
import hashlib
import json
import re
import sqlite3
import textwrap
from pathlib import Path

from ddtp_advisory_triage import triage
from ddtp_build_debian_fallback import INDEX, descriptions
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_offline_review import ROOT, SPOOL, used_revisions
from ddtp_queue_correct_worker import sha
from ddtp_signed_paragraph_memory import apply as apply_memory, build as build_memory
from ddtp_signed_short_memory import apply as apply_short, build as build_short
from ddtp_source_identity import source_identity
from ddtp_structure_gate import source_list_markers, structure_issues

CACHE = ROOT / '.ddtp-offline-ubuntu-candidates.jsonl'
MANIFEST = ROOT / '.ddtp-offline-ubuntu-candidates.manifest.json'
EXCEPTIONS = ROOT / 'DDTP-triage-exceptions.json'
HOLDS = ROOT / 'DDTP-source-holds.json'


def file_sha(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(chunk)
    return digest.hexdigest()


def audit():
    manifest = json.loads(MANIFEST.read_text())
    release = file_sha(INDEX / 'InRelease')
    if (manifest['release_sha256'] != release
            or manifest['cache_sha256'] != file_sha(CACHE)):
        raise ValueError('Ubuntu cache is stale or changed')
    index = INDEX / f'current-description-index-{release}.json'
    raw_index = json.loads(index.read_text())
    if raw_index['release'] != release:
        raise ValueError('Current binary package index differs')
    current = {name: set(md5s) for name, md5s in raw_index['packages'].items()}
    signed_sv = {md5 for md5, _, _ in descriptions(INDEX / 'Translation-sv.bz2')}
    db_path = SPOOL / 'queue.sqlite3'
    with sqlite3.connect(db_path.resolve().as_uri() + '?mode=ro', uri=True) as db:
        used = used_revisions(db, release)
        jobs = dict(db.execute('SELECT status,count(*) FROM jobs GROUP BY status'))
        job_sources = set(db.execute('SELECT package,source FROM jobs'))
    memory = build_memory(verify=False)
    short_memory = build_short()
    exceptions = json.loads(EXCEPTIONS.read_text()) if EXCEPTIONS.exists() else []
    exception_index = {(e.get('package'), e.get('source_sha256'),
                        e.get('candidate_sha256')): e for e in exceptions}
    holds = json.loads(HOLDS.read_text()) if HOLDS.exists() else {}
    counts = collections.Counter()
    examples = collections.defaultdict(list)
    cache_jobs = 0
    packages = set()
    eligible_packages = set()
    with CACHE.open() as stream:
        for line in stream:
            if not line.strip():
                continue
            row = json.loads(line)
            name, source = row['package'], row['source_sha256']
            short, long = row['original_short'], row['original_long']
            packages.add(name)
            cache_jobs += (name, source) in job_sources
            identity = source_identity(row)
            if row['description_md5'] not in current.get(name, set()):
                reason = 'not_current_binary'
            elif ((name, source) in used or
                  (identity and (name, identity) in used)):
                reason = 'used_source_or_alias'
            elif row['description_md5'] in signed_sv:
                reason = 'already_signed_sv'
            elif not row.get('ubuntu_short') or not row.get('ubuntu_paragraphs'):
                reason = 'missing_ubuntu_text'
            elif not all(key in row for key in ('description_md5', 'description_id',
                                                'source_sha256', 'original_short',
                                                'original_long')):
                reason = 'missing_required_field'
            elif sha(short, long) != source:
                reason = 'bad_source_hash'
            elif requires_scope_review(short, long):
                reason = 'scope_review'
            elif RISK.search(short + ' ' + long):
                reason = 'risk_expression'
            elif source_list_markers(long):
                reason = 'list_markers'
            elif len(row['ubuntu_paragraphs']) != len(re.split(
                    r'\n[ \t]*\.[ \t]*\n', long.strip())):
                reason = 'paragraph_count'
            else:
                target = '\n .\n'.join(textwrap.fill(
                    paragraph.strip(), 79, initial_indent=' ', subsequent_indent=' ',
                    break_long_words=False, break_on_hyphens=False)
                    for paragraph in row['ubuntu_paragraphs'])
                item = {key: row[key] for key in ('package', 'description_md5',
                    'description_id', 'source_sha256', 'original_short', 'original_long')}
                item.update(popcon_rank=int(row.get('popcon_rank') or 2147483647),
                    candidate_short=row['ubuntu_short'], candidate_long=target,
                    ubuntu_sources=row.get('ubuntu_sources', []), live_source_checked=False,
                    language_checked=False, second_pass_checked=False, advisory_only=True,
                    provenance='ubuntu candidate; signed Debian source pending verification',
                    draft_variant='ubuntu')
                item = apply_memory(item, memory)
                item = apply_short(item, short_memory)
                if structure_issues(long, item['candidate_long']):
                    reason = 'structure_issues'
                else:
                    report = triage(item)
                    exception = exception_index.get((name, source,
                                                     report['candidate_sha256']))
                    if report['issues'] and not (exception and
                            exception.get('issues') == report['issues'] and
                            exception.get('note', '').strip()):
                        reason = 'advisory_triage'
                    elif (holds.get(name, {}).get('reason') and
                          holds[name].get('source_sha256') == source):
                        reason = 'source_hold'
                    else:
                        reason = 'passes_all_gates'
                        eligible_packages.add(name)
            counts[reason] += 1
            if len(examples[reason]) < 3:
                examples[reason].append({'package': name,
                                         'popcon_rank': row.get('popcon_rank')})
    result = {
        'checked_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'release_sha256': release,
        'cache_sha256': manifest['cache_sha256'],
        'cache_rows': sum(counts.values()),
        'cache_unique_packages': len(packages),
        'cache_source_already_in_jobs': cache_jobs,
        'cache_source_not_in_jobs': sum(counts.values()) - cache_jobs,
        'first_exclusion_counts': dict(counts),
        'first_exclusion_examples': dict(examples),
        'eligible_unique_packages': len(eligible_packages),
        'jobs_total': sum(jobs.values()),
        'job_statuses': jobs,
        'prepare_limit_per_invocation': 50,
        'qa_limit_per_invocation': 50,
        'model_limit_per_invocation': 6,
        'scope': 'read-only Ubuntu-cache census, not semantic approval or publication',
    }
    if result['cache_rows'] != manifest['count']:
        raise ValueError('Cache row count differs from manifest')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = audit()
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(result['first_exclusion_counts'])


if __name__ == '__main__':
    main()
