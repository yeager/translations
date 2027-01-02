#!/usr/bin/env python3
"""Stage workbench drafts only after two explicit local model comparisons and QA."""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import fcntl
import json
import re
import subprocess
import sys
import textwrap
import time
from pathlib import Path

from ddtp_account_language_pass import ROOT
from ddtp_advisory_triage import triage
from ddtp_autonomous_intake import write_json
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_model_account_review import (compare, compare_group_resilient, comparison_groups,
                                       segments as source_segments, unsupported_script)
from ddtp_model_http import transient_model_error
from ddtp_package_flags import blocked_revisions, flag
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_send_parallel import validate
from ddtp_signed_published_sources import is_published, published_sources, recent_live_published
from ddtp_structure_gate import source_list_markers, structure_issues

LOG = ROOT / 'DDTP-workbench-semantic-results.jsonl'
EVIDENCE = ROOT / 'DDTP-separate-language-reviews.json'


def source_held(row):
    """Keep exact source revisions on hold even when model comparisons pass."""
    path = ROOT / 'DDTP-source-holds.json'
    if not path.exists():
        return False
    hold = json.loads(path.read_text()).get(row['package'], {})
    return bool(hold.get('reason') and hold.get('source_sha256') == row.get('source_sha256'))


def revision_blocked(row, blocked):
    """Check exact revision holds before spending model time on a draft."""
    return (row['package'], row['source_sha256'], candidate_sha(row)) in blocked


def append(row):
    with LOG.open('a') as f:
        f.write(json.dumps(row, ensure_ascii=False) + '\n')
        f.flush()


def complete_records(path):
    """Ignore only an unfinished final line while the producer appends."""
    for line in path.read_text().splitlines(keepends=True):
        if not line.endswith('\n'):
            break
        if line.strip():
            yield json.loads(line)


def draft(row, variant='local'):
    if variant not in ('local', 'ubuntu'):
        raise ValueError('Unknown draft variant')
    if variant == 'ubuntu' and not row.get('ubuntu_sources'):
        return None
    if source_held(row):
        return None
    if (not row.get('live_source_checked') or row.get('status') != 'language_review'
            or sha(row['original_short'], row['original_long']) != row['source_sha256']
            or requires_scope_review(row['original_short'], row['original_long'])
            or RISK.search(row['original_short'] + ' ' + row['original_long'])
            or source_list_markers(row['original_long'])):
        return None
    paras = row.get(variant + '_paragraphs')
    short = row.get(variant + '_short')
    if not isinstance(paras, list) or not paras or not short:
        return None
    # Preserve the product name in KDE Plasma descriptions.
    if (('KDE Plasma' in row['original_short'] and 'KDE Plasma' not in short)
            or ('KDE Plasma' in row['original_long'] and 'KDE Plasma' not in ' '.join(paras))):
        return None
    if sum(map(len, paras)) + len(row['original_long']) > 5000:
        return None
    candidate = '\n .\n'.join(textwrap.fill(p.strip(), 79, initial_indent=' ',
        subsequent_indent=' ', break_long_words=False, break_on_hyphens=False) for p in paras)
    result = {k: row[k] for k in ('package', 'popcon_rank', 'description_id', 'description_md5',
                                  'source_sha256', 'original_short', 'original_long')}
    result.update(candidate_short=short.strip(), candidate_long=candidate,
                  language_checked=True, live_source_checked=True, second_pass_checked=False)
    if variant == 'ubuntu':
        result['draft_variant'] = 'ubuntu'
        result['ubuntu_sources'] = row['ubuntu_sources']
    try:
        validate(result)
    except ValueError:
        return None
    if structure_issues(result['original_long'], candidate) or triage(result)['issues']:
        return None
    return result


def memory_draft(row):
    """Recheck a translation-memory suggestion through the normal draft gates."""
    if (row.get('provenance') != 'local_model_with_exact_memory_suggestions'
            or not (row.get('memory_short') or any(row.get('memory_paragraphs') or []))):
        return None
    try:
        source = dict(row, status='language_review',
                      local_short=row['candidate_short'],
                      local_paragraphs=re.split(r'\n[ \t]*\.[ \t]*\n', row['candidate_long'].strip()))
        result = draft(source)
    except (KeyError, TypeError, ValueError):
        return None
    if result:
        result.update(draft_variant='memory', memory_short=row.get('memory_short'),
                      memory_paragraphs=row.get('memory_paragraphs'))
    return result


def candidates():
    existing = {r['package'] for r in json.loads(EVIDENCE.read_text())}
    published = published_sources()
    live_published = recent_live_published()
    blocked = blocked_revisions()
    attempted = set()
    if LOG.exists():
        for r in complete_records(LOG):
            # Older interrupted/test runs may have emitted a rejection without
            # an identity. It cannot describe an attempted revision.
            if not all(r.get(k) for k in ('package', 'source_sha256', 'candidate_sha256')):
                continue
            retry_delay = 120 if transient_model_error(r.get('error', '')) else 86400
            if r.get('status') != 'error' or time.time()-r.get('timestamp', 0) < retry_delay:
                attempted.add((r['package'], r['source_sha256'], r['candidate_sha256']))
    found = {}
    # Assistant-curated Ubuntu matches retain their source provenance and
    # still pass the ordinary two-model comparison and five-tool gates.
    for curated in sorted(ROOT.glob('DDTP-ubuntu-curated-advisory-[0-9][0-9][0-9].json')):
        verification = curated.with_name(curated.stem + '-source-verification.json')
        if not verification.exists():
            continue
        signed = json.loads(verification.read_text())['signed_sources']
        for row in json.loads(curated.read_text()):
            if (signed.get(row['package'], {}).get('source_sha256') != row.get('source_sha256')
                    or row['package'] in existing
                    or is_published(row, published)
                    or (row['package'], row['source_sha256']) in live_published):
                continue
            source = dict(row, status='language_review',
                          local_short=row['candidate_short'],
                          local_paragraphs=re.split(r'\n[ \t]*\.[ \t]*\n', row['candidate_long'].strip()))
            item = draft(source)
            if (item and not revision_blocked(item, blocked)
                    and (item['package'], item['source_sha256'], candidate_sha(item)) not in attempted):
                item.update(draft_variant='ubuntu_curated', ubuntu_sources=row.get('ubuntu_sources', []))
                found.setdefault(item['package'], (item, curated.name))
    # Prefer exact reviewed-memory suggestions for the same source. They still
    # require both semantic passes and the full five-tool report before staging.
    for path in sorted(ROOT.glob('DDTP-advisory-memory-*.json'),
                       key=lambda p: p.stat().st_mtime, reverse=True):
        if not re.fullmatch(r'DDTP-advisory-memory-[a-f0-9]{16}\.json', path.name):
            continue
        try:
            rows = json.loads(path.read_text())
        except (ValueError, OSError):
            continue
        for row in rows:
            if (row.get('package') in existing or is_published(row, published)
                    or (row.get('package'), row.get('source_sha256')) in live_published):
                continue
            item = memory_draft(row)
            if (item and not revision_blocked(item, blocked)
                    and (item['package'], item['source_sha256'], candidate_sha(item)) not in attempted):
                found.setdefault(item['package'], (item, path.name))
    for path in sorted(ROOT.glob('DDTP-review-workbench-*.json'),
                       key=lambda p: p.stat().st_mtime, reverse=True):
        try:
            rows = json.loads(path.read_text())
        except (ValueError, OSError):
            continue
        if not isinstance(rows, list):
            continue
        for row in rows:
            if (row.get('package') in existing or is_published(row, published)
                    or (row.get('package'), row.get('source_sha256')) in live_published):
                continue
            for variant in ('local', 'ubuntu'):
                try:
                    item = draft(row, variant)
                except (KeyError, TypeError, ValueError):
                    continue
                if not item:
                    continue
                if revision_blocked(item, blocked):
                    continue
                key = (item['package'], item['source_sha256'], candidate_sha(item))
                if key not in attempted:
                    found.setdefault(item['package'], (item, path.name))
                    break
    return sorted(found.values(), key=lambda p: (p[0].get('popcon_rank') or 2147483647,
                                                 p[0]['package']))


def comparison_metadata(entry):
    """Describe local comparisons without implying a DDTSS account review."""
    try:
        pairs = source_segments(entry.get('item', {}))
    except (KeyError, ValueError):
        pairs = []
    def complete(segments):
        return (bool(pairs) and isinstance(segments, list) and len(segments) == len(pairs)
                and all(s.get('index') == i and s.get('verdict') == 'equivalent'
                        and isinstance(s.get('reason'), str) and s['reason'].strip()
                        and not unsupported_script(s['reason'], *pairs[i])
                        for i, s in enumerate(segments)))
    if entry.get('manual_note'):
        separate = entry.get('separate_local_comparison') or {}
        from ddtp_agent_review_evidence import verified_pass
        agent_pass = verified_pass(entry) if separate.get('method') == 'separate_local_agent' else False
        if separate.get('method') == 'separate_local_model':
            from ddtp_legacy_model_review import verified_model_pass
            bound_model_pass = verified_model_pass(entry)
        else:
            bound_model_pass = False
        model_pass = (separate.get('passed') is True
                         and separate.get('role') == 'malin'
                         and separate.get('model') == 'qwen3-local'
                         and isinstance(separate.get('timestamp'), (int, float))
                         and complete(separate.get('segments')))
        passes = 1 + int(agent_pass or bound_model_pass or model_pass)
    else:
        passes = (int(complete(entry.get('first'))) + int(complete(entry.get('second')))
                  if entry.get('status') == 'compared' else 0)
    return dict(local_comparison_passes=passes, second_pass_checked=passes >= 2,
                independent_account_review=False)


def reviewed_stage_row(row, entry):
    """Set the local-review flag only from complete, hash-bound comparisons."""
    key = (row['package'], row['source_sha256'], candidate_sha(row))
    model_or_account = (entry.get('status') == 'compared'
                        and entry.get('protocol') == 'yeager-malin-source-v1')
    local_assistant = (entry.get('status') == 'local_assistant_compared'
                       and entry.get('protocol') is None
                       and isinstance(entry.get('manual_note'), str)
                       and bool(entry['manual_note'].strip())
                       and entry.get('independent_account_review') is False)
    if (not (model_or_account or local_assistant)
            or tuple(entry.get(k) for k in ('package', 'source_sha256', 'candidate_sha256')) != key
            or sha(row['original_short'], row['original_long']) != key[1]
            or not entry.get('compared_at')):
        raise ValueError('Comparison identity or status differs')
    item = entry.get('item') or {}
    if (item.get('package') != key[0] or item.get('source_sha256') != key[1]
            or candidate_sha(item) != key[2]):
        raise ValueError('Compared text differs')
    meta = comparison_metadata(entry)
    if not (meta['second_pass_checked'] or
            isinstance(entry.get('manual_note'), str) and entry['manual_note'].strip()):
        raise ValueError('Complete source comparison missing')
    return dict(row, language_checked=True, **meta)


def stage(accepted):
    from ddtp_surface_language import issues as surface_issues
    blocked = blocked_revisions()
    eligible = []
    for row, entry in accepted:
        if source_held(row):
            print(row['package'], 'source held', flush=True)
            continue
        problems = surface_issues(row)
        if problems:
            flag(row['package'], 'manual_hold', '; '.join(problems),
                 row['source_sha256'], candidate_sha(row))
            continue
        if (row['package'], row['source_sha256'], candidate_sha(row)) in blocked:
            continue
        if (requires_scope_review(row['original_short'], row['original_long'])
                or RISK.search(row['original_short'] + ' ' + row['original_long'])):
            continue
        try:
            row = reviewed_stage_row(row, entry)
        except (ValueError, KeyError, TypeError) as exc:
            append(dict(entry, package=row['package'], source_sha256=row['source_sha256'],
                        candidate_sha256=candidate_sha(row), status='qa_rejected',
                        stage_error=str(exc), timestamp=time.time()))
            print(row.get('package'), 'comparison rejected', str(exc), flush=True)
            continue
        try:
            validate(row)
        except ValueError as exc:
            flag(row['package'], 'manual_hold', str(exc), row['source_sha256'], candidate_sha(row))
            append(dict(entry, status='qa_rejected', stage_error=str(exc), timestamp=time.time()))
            print(row['package'], 'staging rejected', str(exc), flush=True)
            continue
        eligible.append((row, entry))
    accepted = eligible
    if not accepted:
        print('No eligible revisions after language checks', flush=True)
        return
    # Reserve a fresh batch name while holding the stage lock. Evidence is
    # published only after the five-tool report is complete.
    for n in range(431, 1000000):
        batch = ROOT / f'DDTP-archive-yeager-reviewed-{n:03d}.json'
        try:
            with batch.open('x') as reserved:
                reserved.write('[]\n')
            break
        except FileExistsError:
            continue
    else:
        raise RuntimeError('No free archive batch numbers')
    rows = []
    for row, entry in accepted:
        rows.append(dict(row, **comparison_metadata(entry), review_stage='yeager_local',
            review_note=(entry.get('manual_note') or
                'Två separata lokala Qwen3-källjämförelser. Ingen mänsklig attest.')))
    write_json(batch, rows)
    subprocess.run([sys.executable, str(ROOT/'ddtp_alla_granskningar.py'), str(batch)],
                   check=True, cwd=ROOT, timeout=900)
    report = json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
    checks = {r['package']: r for r in report['rows']}
    evidence = []
    for row, entry in accepted:
        q = checks[row['package']]
        if not q['all_five_reports_current'] or q['lint_errors']:
            append(dict(entry, status='qa_rejected', item=None, timestamp=time.time()))
            continue
        evidence.append(dict(batch=batch.name, package=row['package'],
            source_sha256=row['source_sha256'], candidate_sha256=candidate_sha(row),
            review_method=('local_assistant_source_comparison' if entry.get('manual_note')
                           else 'local_model_separate_source_comparisons'),
            review_note=(entry.get('manual_note') or
                'Två lokala Qwen3-pass jämförde samtliga stycken. Ingen mänsklig attest.'),
            compared_at=entry['compared_at']))
    with (ROOT / '.ddtp-independent-evidence.lock').open('a') as evidence_lock:
        fcntl.flock(evidence_lock, fcntl.LOCK_EX)
        current = json.loads(EVIDENCE.read_text())
        blocked = blocked_revisions()
        replacements = []
        from ddtp_changed_source_recovery import replacement_for, MANIFEST
        evidence_names = {r['package'] for r in evidence}
        changed = {}
        for row, entry in accepted:
            proof = entry.get('changed_source_replacement')
            if not proof or row['package'] not in evidence_names:
                continue
            if replacement_for(row) != proof:
                raise ValueError('Changed-source receipt changed during staging')
            for old in current:
                if old.get('package') == row['package'] and (
                    old.get('source_sha256') != proof['old_source_sha256']
                    or old.get('candidate_sha256') != proof['old_candidate_sha256']):
                    raise ValueError('Existing language evidence requires reconciliation')
            changed[row['package']] = proof
        for new in evidence:
            for old in current:
                old_key = (old.get('package'), old.get('source_sha256'),
                           old.get('candidate_sha256'))
                if (new['package'] in changed and old_key[0] == new['package']
                    or (old_key[:2] == (new['package'], new['source_sha256'])
                        and old_key[2] != new['candidate_sha256'] and old_key in blocked)):
                    replacements.append(old)
        if replacements:
            history = ROOT / 'DDTP-language-review-replacements.jsonl'
            with history.open('a') as stream:
                for old in replacements:
                    stream.write(json.dumps(old, ensure_ascii=False) + '\n')
            current = [r for r in current if r not in replacements]
        if changed:
            manifest = json.loads(MANIFEST.read_text()) if MANIFEST.exists() else {}
            with (ROOT / 'DDTP-source-replacement-history.jsonl').open('a') as stream:
                for name in changed:
                    if name in manifest:
                        stream.write(json.dumps(dict(package=name, previous=manifest[name]),
                                                ensure_ascii=False) + '\n')
            manifest.update(changed)
            write_json(MANIFEST, manifest)
        names = {r['package'] for r in current}
        current.extend(r for r in evidence if r['package'] not in names)
        write_json(EVIDENCE, current)
    print(batch.name, 'evidence', len(evidence), flush=True)


def correct_draft(prior):
    """Make one local proposal and compare it twice before staging."""
    from ddtp_model_correction_proposals import propose, deterministic_proposal
    row = prior['item']
    entry = dict(package=row['package'], source_sha256=row['source_sha256'],
                 candidate_sha256=prior['candidate_sha256'], parent_sha256=prior['candidate_sha256'],
                 origin=prior['origin'], timestamp=time.time(), model='qwen3-local',
                 protocol='yeager-malin-source-v1')
    try:
        if deterministic_proposal(row) is not None:
            entry['proposal_method'] = 'deterministic_grammar_v1'
        proposal = propose(row, prior.get('second') or prior.get('first') or [])
        if candidate_sha(proposal) == prior['candidate_sha256'] or triage(proposal)['issues']:
            raise ValueError('Unchanged proposal or unresolved structural terminology flags')
        entry.update(candidate_sha256=candidate_sha(proposal), item=proposal)
        entry['first'] = compare(proposal, 'yeager')
        if all(s['verdict'] == 'equivalent' for s in entry['first']):
            entry['second'] = compare(proposal, 'malin')
        if entry.get('second') and all(s['verdict'] == 'equivalent' for s in entry['second']):
            entry.update(status='compared', compared_at=time.time())
        else:
            entry['status'] = 'needs_check'
    except (OSError, ValueError, KeyError, TypeError) as exc:
        entry.update(status='correction_needs_check', error=str(exc)[:300])
    return entry



def correction_already_attempted(key, item, attempted, deterministic_attempted):
    """Allow one new grammar repair after an earlier model-only attempt."""
    if key not in attempted:
        return False
    if key in deterministic_attempted or not item:
        return True
    from ddtp_model_correction_proposals import deterministic_proposal
    try:
        return deterministic_proposal(item) is None
    except (ValueError, KeyError, TypeError):
        return True


def correct_pending(limit, parallel):
    records = list(complete_records(LOG)) if LOG.exists() else []
    staged = {r['package'] for r in json.loads(EVIDENCE.read_text())}
    published = published_sources()
    live_published = recent_live_published()
    attempted = {(r.get('package'), r.get('source_sha256'), r.get('parent_sha256'))
                 for r in records if r.get('parent_sha256')
                 and not (r.get('status') == 'correction_needs_check'
                          and transient_model_error(r.get('error', ''))
                          and time.time() - r.get('timestamp', 0) >= 120)}
    deterministic_attempted = {(r.get('package'), r.get('source_sha256'), r.get('parent_sha256'))
                               for r in records if r.get('proposal_method') == 'deterministic_grammar_v1'}
    eligible = {}
    for record in records:
        key = (record.get('package'), record.get('source_sha256'), record.get('candidate_sha256'))
        if (record.get('status') != 'needs_check' or record.get('package') in staged
                or record.get('protocol') != 'yeager-malin-source-v1'
                or record.get('parent_sha256')
                or correction_already_attempted(key, record.get('item'), attempted, deterministic_attempted)):
            continue
        if not record.get('item'):
            # Older pilot records kept only the origin and hashes.
            try:
                origin = json.loads((ROOT / record['origin']).read_text())
                source = next(r for r in origin if r['package'] == record['package']
                              and r.get('source_sha256') == record['source_sha256'])
                item = draft(source)
                if not item or candidate_sha(item) != record['candidate_sha256']:
                    continue
                record = dict(record, item=item)
            except (OSError, ValueError, KeyError, StopIteration):
                continue
        item = record['item']
        if (source_held(item)
                or requires_scope_review(item['original_short'], item['original_long'])
                or RISK.search(item['original_short'] + ' ' + item['original_long'])):
            continue
        if (not is_published(record['item'], published)
                and (record['package'], record['source_sha256']) not in live_published):
            eligible[key] = record
    jobs = sorted(eligible.values(), key=lambda r: (r['item'].get('popcon_rank') or 2147483647,
                                                     r['package']))[:limit]
    # Grammar-only repairs can share comparison requests. Each result still
    # retains its original parent revision and two complete comparison passes.
    from ddtp_model_correction_proposals import deterministic_proposal
    grouped, remaining, parents = [], [], {}
    for prior in jobs:
        try:
            proposal = deterministic_proposal(prior['item'])
            if (proposal is None or triage(proposal)['issues']
                    or candidate_sha(proposal) == prior['candidate_sha256']):
                remaining.append(prior)
                continue
        except (ValueError, KeyError, TypeError):
            remaining.append(prior)
            continue
        identity = (proposal['package'], proposal['source_sha256'], candidate_sha(proposal))
        if identity in parents and parents[identity] != prior['candidate_sha256']:
            print(proposal['package'], 'held: ambiguous proposal parent', flush=True)
            continue
        grouped.append((proposal, prior['origin']))
        parents[identity] = prior['candidate_sha256']
    def record(entry):
        append(entry)
        print(entry['package'], 'correction', entry['status'], flush=True)
    for entry in compare_grammar_groups(grouped, parents):
        record(entry)
    with ThreadPoolExecutor(max_workers=parallel) as executor:
        for entry in executor.map(correct_draft, remaining):
            record(entry)



def compare_grammar_groups(jobs, parents):
    for group in draft_groups(jobs):
        for entry in compare_draft_group(group):
            entry.update(parent_sha256=parents[(entry['package'], entry['source_sha256'],
                                                entry['candidate_sha256'])],
                         proposal_method='deterministic_grammar_v1')
            yield entry


def compare_draft(job):
    row, origin = job
    entry = dict(package=row['package'], source_sha256=row['source_sha256'],
                 candidate_sha256=candidate_sha(row), origin=origin, timestamp=time.time(),
                 model='qwen3-local', protocol='yeager-malin-source-v1', item=row)
    try:
        entry['first'] = compare(row, 'yeager')
        if all(s['verdict'] == 'equivalent' for s in entry['first']):
            entry['second'] = compare(row, 'malin')
        if entry.get('second') and all(s['verdict'] == 'equivalent' for s in entry['second']):
            entry.update(status='compared', compared_at=time.time())
        else:
            entry['status'] = 'needs_check'
    except (OSError, ValueError, KeyError, TypeError) as exc:
        entry.update(status='error', error=str(exc)[:300])
    return entry



def compare_draft_group(jobs, max_rows=5):
    """Run two separate source-comparison requests, retaining per-row evidence."""
    entries = []
    for row, origin in jobs:
        entries.append(dict(package=row['package'], source_sha256=row['source_sha256'],
            candidate_sha256=candidate_sha(row), origin=origin, timestamp=time.time(),
            model='qwen3-local', protocol='yeager-malin-source-v1', item=row))

    def run_pass(indices, account):
        result = {}
        errors = {}
        selected = [(0, (account, entries[i]['package'], entries[i]['source_sha256'],
                         entries[i]['candidate_sha256']), jobs[i][0]) for i in indices]
        for group in comparison_groups(selected, max_rows=min(max_rows, 5), max_chars=6000):
            compared, failed = compare_group_resilient(group)
            result.update(compared)
            errors.update({key[1:]: error for key, error in failed.items()})
        return {key[1:]: value for key, value in result.items()}, errors

    try:
        first, errors = run_pass(range(len(jobs)), 'yeager')
        ready = []
        for i, entry in enumerate(entries):
            identity = (entry['package'], entry['source_sha256'], entry['candidate_sha256'])
            if identity in errors:
                entry.update(status='error', error=errors[identity])
                continue
            entry['first'] = first[identity]
            if all(p['verdict'] == 'equivalent' for p in entry['first']):
                ready.append(i)
            else:
                entry['status'] = 'needs_check'
        second, errors = run_pass(ready, 'malin') if ready else ({}, {})
        for i in ready:
            entry = entries[i]
            identity = (entry['package'], entry['source_sha256'], entry['candidate_sha256'])
            if identity in errors:
                entry.update(status='error', error=errors[identity])
                continue
            entry['second'] = second[identity]
            if all(p['verdict'] == 'equivalent' for p in entry['second']):
                entry.update(status='compared', compared_at=time.time())
            else:
                entry['status'] = 'needs_check'
    except (OSError, ValueError, KeyError, TypeError) as exc:
        # Keep completed evidence, and defer incomplete comparisons.
        for entry in entries:
            if 'status' not in entry:
                entry.update(status='error', error=str(exc)[:300])
    return entries


def draft_groups(jobs):
    # Keep distinct revisions of the same package separate.
    from collections import defaultdict, deque
    indexed = []
    by_identity = defaultdict(deque)
    for row, origin in jobs:
        key = ('yeager', row['package'], row['source_sha256'], candidate_sha(row))
        indexed.append((0, key, row))
        by_identity[key].append((row, origin))
    return [[by_identity[key].popleft() for _, key, _ in group]
            for group in comparison_groups(indexed)]


def persist_comparisons(groups, parallel, runner=compare_draft_group):
    """Checkpoint completed groups even if an earlier group is still waiting."""
    with ThreadPoolExecutor(max_workers=parallel) as executor:
        futures=[executor.submit(runner, group) for group in groups]
        for future in as_completed(futures):
            for entry in future.result():
                append(entry)
                print(entry['package'], entry['status'], flush=True)

def batch_due(accepted, batch_size, first_batch, max_age_hours=6, now=None):
    if not accepted:
        return False
    now = time.time() if now is None else now
    oldest = min(record['compared_at'] for _, record in accepted)
    return (len(accepted) >= batch_size or (first_batch and len(accepted) >= 10)
            or now - oldest >= max_age_hours * 3600)


def flush_pending(args):
    # Staging uses a separate lock so a long model request cannot delay
    # already compared drafts. The inference worker uses this lock too.
    with (ROOT / '.ddtp-workbench-stage.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        _flush_pending(args)


def _flush_pending(args):
    # Accumulate comparisons into larger immutable batches. This avoids
    # exhausting the three-digit batch namespace on small inference runs.
    evidence = json.loads(EVIDENCE.read_text())
    staged = {r['package'] for r in evidence}
    pending = {}
    blocked = blocked_revisions()
    published_live = recent_live_published()
    if LOG.exists():
        for record in complete_records(LOG):
            key = tuple(record.get(k) for k in ('package', 'source_sha256', 'candidate_sha256'))
            if (record.get('status') in ('qa_rejected', 'withdrawn') or key in blocked
                    or key[:2] in published_live):
                pending.pop(key, None)
                continue
            item = record.get('item')
            if item and source_held(item):
                pending.pop(key, None)
                continue
            if (record.get('status') == 'compared' and item and key[0] not in staged
                    and record.get('protocol') == 'yeager-malin-source-v1'
                    and sha(item['original_short'], item['original_long']) == key[1]
                    and candidate_sha(item) == key[2]):
                pending[key] = (item, record)
    unique = {}
    for item, record in sorted(pending.values(), key=lambda pair: pair[1]['compared_at']):
        unique[item['package']] = (item, record)
    accepted = list(unique.values())
    first_batch = not any(r.get('review_method') == 'local_model_separate_source_comparisons'
                          for r in evidence)
    if accepted and (args.flush or batch_due(accepted, args.batch_size, first_batch,
                                             args.max_age_hours)):
        stage(accepted[:args.batch_size])



def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--limit', type=int, default=3)
    parser.add_argument('--dry-run', action='store_true')
    parser.add_argument('--batch-size', type=int, default=200)
    parser.add_argument('--max-age-hours', type=float, default=6,
                        help='Maximum time to accumulate compared drafts')
    parser.add_argument('--flush', action='store_true')
    parser.add_argument('--flush-only', action='store_true', help='Stage already compared drafts without new model requests')
    parser.add_argument('--stage-ready', action='store_true',
                        help='Stage due drafts without forcing a batch or making model requests')
    parser.add_argument('--corrections', action='store_true')
    parser.add_argument('--parallel', type=int, default=1)
    parser.add_argument('--correction-limit', type=int, default=12)
    args = parser.parse_args()
    if (not 1 <= args.limit <= 20 or not 1 <= args.batch_size <= 500
            or not 1 <= args.parallel <= 2 or not 1 <= args.correction_limit <= 20
            or not 0.25 <= args.max_age_hours <= 24):
        parser.error('limit must be 1..20, batch-size 1..500 and parallel 1..2')
    if args.flush_only or args.stage_ready:
        args.flush = args.flush_only or args.flush
        flush_pending(args)
        return
    with (ROOT / '.ddtp-workbench-semantic.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        flush_pending(args)
        jobs = candidates()
        if args.dry_run:
            print('Eligible drafts', len(jobs))
            return
        persist_comparisons(draft_groups(jobs[:args.limit]), args.parallel)
        if args.corrections:
            correct_pending(args.correction_limit, args.parallel)
        flush_pending(args)


if __name__ == '__main__':
    main()
