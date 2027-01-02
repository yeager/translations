#!/usr/bin/env python3
"""Compare signed Swedish descriptions with their English sources locally."""
import argparse
import csv
import fcntl
import hashlib
import json
import time
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_package_flags import blocked_revisions
from ddtp_model_account_review import compare_group, comparison_groups, segments, MODEL
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_structure_gate import structure_issues

ROOT = Path(__file__).resolve().parent
LOG = ROOT / 'DDTP-signed-semantic-checks.jsonl'


def identity(row):
    return (row.get('release_sha256'), row.get('package'),
            row.get('source_sha256'), candidate_sha(row))


def history(path):
    if not path.exists():
        return {}
    result = {}
    for line in path.read_text().splitlines():
        try:
            row = json.loads(line)
            key = tuple(row.get(k) for k in ('release_sha256', 'package',
                                            'source_sha256', 'candidate_sha256'))
            result[key] = row
        except (ValueError, TypeError):
            continue
    return result


def eligible(folder, release, ranks, previous, now):
    jobs = []
    blocked = blocked_revisions()
    for report in sorted(folder.glob('DDTP-signed-qa-inventory-*-alla-granskningar.json')):
        try:
            qa = json.loads(report.read_text())
            batch = report.with_name(report.name.replace('-alla-granskningar.json', '.json'))
            raw = batch.read_bytes()
            if hashlib.sha256(raw).hexdigest() != qa['batch_sha256']:
                continue
            checks = {q['package']: q for q in qa['rows']}
            for r in json.loads(raw):
                q = checks.get(r['package'], {})
                if (r.get('release_sha256') != release or not q.get('all_five_reports_current')
                    or q.get('lint_errors') or q.get('source_sha256') != r.get('source_sha256')
                    or q.get('candidate_sha256') != candidate_sha(r)
                    or sha(r['original_short'], r['original_long']) != r['source_sha256']
                    or requires_scope_review(r['original_short'], r['original_long'])
                    or RISK.search(r['original_short']+' '+r['original_long'])
                    or structure_issues(r['original_long'], r['candidate_long'])
                    or len(r['original_long']) + len(r['candidate_long']) > 5000):
                    continue
                try:
                    segments(r)
                except ValueError:
                    continue
                key = identity(r)
                if key[1:] in blocked:
                    continue
                prior = previous.get(key, {})
                if prior.get('status') in ('equivalent', 'needs_check'):
                    continue
                if prior.get('timestamp', 0) > now-3600:
                    continue
                jobs.append((ranks.get(r['package'], 2147483647), key, r))
        except (OSError, ValueError, KeyError, TypeError):
            continue
    return sorted(jobs, key=lambda j: (j[0], j[1]))



def reusable_evidence(key, prior, row):
    """Reuse advisory comparisons only for identical source and target text."""
    from ddtp_model_account_review import segments
    if (not prior or prior.get('status')!='equivalent' or prior.get('model')!=MODEL
        or (prior.get('package'),prior.get('source_sha256'),prior.get('candidate_sha256'))!=key[1:]
        or prior.get('release_sha256')==key[0]):
        return None
    parts=prior.get('segments', [])
    if (len(parts)!=len(segments(row)) or not parts
        or any(p.get('index')!=i or p.get('verdict')!='equivalent' for i,p in enumerate(parts))):
        return None
    return dict(prior, release_sha256=key[0], reused_from_release=prior['release_sha256'],
                reused_at=time.time(), advisory_only=True)


def exclude_assistant_comparisons(jobs, root):
    from ddtp_manual_signed_tmx import verified_comparisons
    keys={(r['package'],r['source_sha256'],candidate_sha(r))
          for r,_ in verified_comparisons(root)}
    remaining=[job for job in jobs if job[1][1:] not in keys]
    return remaining,len(jobs)-len(remaining)


def exclude_superseded_signed_text(jobs, records, rows):
    """Defer only exact signed text replaced by a verified saved correction."""
    superseded = set()
    for name, row in rows.items():
        receipt = records.get(name, {})
        old = row.get('signed_previous_sha256')
        if (old and old != candidate_sha(row)
            and receipt.get('status') == 'saved_verified'
            and receipt.get('account') == 'yeager'
            and receipt.get('description_id')
            and receipt.get('source_sha256') == row.get('source_sha256')
            and receipt.get('candidate_sha256') == candidate_sha(row)):
            superseded.add((name, row['source_sha256'], old))
    remaining = [job for job in jobs if job[1][1:] not in superseded]
    return remaining, len(jobs) - len(remaining)


def publish_status(release, remaining, assistant_reused=0, superseded=0):
    entries = [r for key, r in history(LOG).items() if key[0] == release]
    counts = {status: sum(r.get('status') == status for r in entries)
              for status in ('equivalent', 'needs_check', 'error')}
    write_json(ROOT/'DDTP-signed-semantic-status.json',
               dict(release_sha256=release, model=MODEL, advisory_only=True,
                    checked_at=time.time(), eligible_remaining=remaining,
                    assistant_comparisons_reused=assistant_reused,
                    superseded_signed_text_deferred=superseded, **counts))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--limit', type=int, default=3)
    parser.add_argument('--dry-run', action='store_true')
    parser.add_argument('--reuse-only', action='store_true', help='Wait for the current worker and reuse exact evidence without model calls')
    args = parser.parse_args()
    if not 1 <= args.limit <= 6:
        parser.error('limit must be 1..6')
    with (ROOT / '.ddtp-signed-semantic.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX if args.reuse_only else fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        status = json.loads((ROOT/'DDTP-signed-qa-status.json').read_text())
        release = status['release_sha256']
        if len(release) != 64 or any(c not in '0123456789abcdef' for c in release):
            raise ValueError('Invalid release hash')
        with (ROOT/'.ddtp-current-popcon.tsv').open() as stream:
            ranks = {r['paket']: int(r['popcon_rank']) for r in csv.DictReader(stream, delimiter='\t')}
        jobs = eligible(ROOT/'.ddtp-signed-qa'/release, release, ranks, history(LOG), time.time())
        # A separate, hash-bound assistant comparison already covers these
        # exact texts. Keep its provenance separate from model results.
        jobs,assistant_reused=exclude_assistant_comparisons(jobs,ROOT)
        from ddtp_current_submitted_revisions import current_submitted_index
        records, rows = current_submitted_index(ROOT)
        jobs, superseded = exclude_superseded_signed_text(jobs, records, rows)
        # A new signed release does not invalidate a comparison of identical
        # texts. Keep the original comparison timestamp and its release provenance.
        prior={}
        for key, entry in history(LOG).items():
            if key[0]!=release and entry.get('status')=='equivalent':
                prior[key[1:]]=entry
        reused=[]
        for _, key, row in jobs:
            entry=reusable_evidence(key,prior.get(key[1:]),row)
            if entry:reused.append(entry)
        if reused and not args.dry_run:
            with LOG.open('a') as out:
                fcntl.flock(out,fcntl.LOCK_EX)
                for entry in reused:out.write(json.dumps(entry,ensure_ascii=False)+'\n')
                out.flush()
        reused_keys={tuple(r.get(k) for k in ('release_sha256','package','source_sha256','candidate_sha256'))
                     for r in reused}
        jobs=[job for job in jobs if job[1] not in reused_keys]
        print('Exact prior comparisons reusable',len(reused),flush=True)
        if args.reuse_only:
            publish_status(release, len(jobs), assistant_reused, superseded)
            print('Evidence reuse completed',len(reused),flush=True)
            return
        selected = jobs[:args.limit]
        print('Signed semantic candidates', len(jobs), 'selected', len(selected), flush=True)
        if args.dry_run:
            return
        publish_status(release, len(jobs), assistant_reused, superseded)
        for group in comparison_groups(selected):
            results = {}
            errors = {}
            try:
                results = compare_group(group)
            except OSError as exc:
                print('Model connection deferred:', str(exc)[:160], flush=True)
                return
            except (ValueError, KeyError, TypeError):
                # Isolate malformed responses so one package cannot block the queue.
                for job in group:
                    try:
                        results.update(compare_group([job]))
                    except OSError as exc:
                        print('Model connection deferred:', str(exc)[:160], flush=True)
                        return
                    except (ValueError, KeyError, TypeError) as exc:
                        errors[job[1]] = str(exc)[:160]
            with LOG.open('a') as out:
                fcntl.flock(out, fcntl.LOCK_EX)
                for _, key, row in group:
                    parts = results.get(key, [])
                    status = ('error' if key in errors else
                              'equivalent' if all(p['verdict'] == 'equivalent' for p in parts)
                              and parts else 'needs_check')
                    entry = dict(release_sha256=key[0], package=key[1], source_sha256=key[2],
                        candidate_sha256=key[3], model=MODEL, segments=parts, status=status,
                        timestamp=time.time(), advisory_only=True)
                    if key in errors:
                        entry['error'] = errors[key]
                    out.write(json.dumps(entry, ensure_ascii=False)+'\n')
                    print(key[1], status, flush=True)
                out.flush()
        publish_status(release, len(jobs) - len(selected), assistant_reused)


if __name__ == '__main__':
    main()
