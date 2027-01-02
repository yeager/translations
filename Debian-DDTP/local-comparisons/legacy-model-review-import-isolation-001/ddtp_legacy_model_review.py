#!/usr/bin/env python3
"""Checkpoint exact local model comparisons for a prepared legacy batch.

This is a local model pass, never a Malin person/account vote or a DDTSS write.
Only a complete hash-bound report can enter the legacy binder.
"""
import fcntl
import hashlib
import json
import os
import re
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent

from ddtp_legacy_review_batch import digest  # noqa: E402
from ddtp_model_account_review import (comparison_groups, compare_group_resilient,
                                       segments, unsupported_script)  # noqa: E402
from ddtp_queue_correct_worker import candidate_sha, sha  # noqa: E402

MODEL = 'qwen3-local'
CHECKPOINT = ROOT / '.ddtp-legacy-model-review'


def pair_hash(pair):
    return hashlib.sha256((pair[0] + '\n' + pair[1]).encode()).hexdigest()


def atomic_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile('w', encoding='utf-8', dir=path.parent,
                                     prefix='.' + path.name + '.', delete=False) as stream:
        temp = Path(stream.name)
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write('\n')
        stream.flush()
        os.fsync(stream.fileno())
    temp.replace(path)


def validate_row(row, finding):
    """Reject missing, stale or generic model segment results."""
    pairs = segments(row)
    result = finding.get('segments')
    if (finding.get('package') != row['package']
            or finding.get('source_sha256') != sha(row['original_short'], row['original_long'])
            or finding.get('candidate_sha256') != candidate_sha(row)
            or not pairs or not isinstance(result, list) or len(result) != len(pairs)):
        raise ValueError('Incomplete exact model revision: ' + row['package'])
    generic = {'same meaning', 'meaning preserved', 'translation is correct',
               'equivalent meaning', 'correct translation with equivalent meaning',
               'aligned list items checked individually'}
    for i, (part, pair) in enumerate(zip(result, pairs, strict=True)):
        reason = part.get('reason')
        if (part.get('index') != i or part.get('pair_sha256') != pair_hash(pair)
                or part.get('verdict') not in ('equivalent', 'uncertain', 'incorrect')
                or not isinstance(reason, str) or not reason.strip()
                or reason.strip().lower() in generic
                or unsupported_script(reason, *pair)):
            raise ValueError('Incomplete model segment: ' + row['package'])
    verdict = ('incorrect' if any(s['verdict'] == 'incorrect' for s in result) else
               'uncertain' if any(s['verdict'] == 'uncertain' for s in result) else 'equivalent')
    if finding.get('verdict') != verdict:
        raise ValueError('Incorrect aggregate model verdict: ' + row['package'])
    return finding


def validate_report(batch, qa_path, path):
    import subprocess
    from linta_ddtp_batch import LINTER
    report = json.loads(path.read_text())
    rows = json.loads(batch.read_text())
    qa = json.loads(qa_path.read_text())
    revision = subprocess.check_output(['git', '-C', str(LINTER.parent),
                                        'rev-parse', 'HEAD'], text=True).strip()
    if (report.get('reviewer_kind') != 'local_model'
            or report.get('model') != MODEL
            or report.get('independent_account_review') is not False
            or report.get('batch') != batch.name
            or report.get('batch_sha256') != digest(batch)
            or report.get('qa_report') != qa_path.name
            or report.get('qa_sha256') != digest(qa_path)
            or qa.get('batch_sha256') != digest(batch)
            or qa.get('linter_revision') != revision
            or qa.get('all_five_reports_current') != len(rows)
            or set(qa.get('tools', [])) != {'svlang', 'hunspell-sv', 'swedish-tm',
                                            'l10n-lint', 'swedish-foss-terminology'}
            or report.get('signed_source_verified') is not True
            or len(report.get('rows', [])) != len(rows)):
        raise ValueError('Incomplete or stale local model report')
    findings = {r['package']: r for r in report['rows']}
    if len(findings) != len(rows) or len({r['package'] for r in rows}) != len(rows):
        raise ValueError('Duplicate or missing model finding')
    for row in rows:
        validate_row(row, findings[row['package']])
    return findings


def verified_model_pass(entry, root=ROOT):
    """Reopen the complete report; an inline model claim alone is insufficient."""
    separate = entry.get('separate_local_comparison') or {}
    name = separate.get('report')
    if (separate.get('method') != 'separate_local_model'
            or not isinstance(name, str) or Path(name).name != name
            or separate.get('independent_account_review') is not False):
        return False
    try:
        path = root / name
        if digest(path) != separate.get('report_sha256'):
            return False
        report = json.loads(path.read_text())
        batch = root / report['batch']
        qa = root / report['qa_report']
        findings = validate_report(batch, qa, path)
        item = entry['item']
        name = item['package']
        finding = findings[name]
        return (entry.get('source_sha256') == finding['source_sha256']
                and entry.get('candidate_sha256') == finding['candidate_sha256']
                and sha(item['original_short'], item['original_long']) == finding['source_sha256']
                and candidate_sha(item) == finding['candidate_sha256']
                and separate.get('passed') is True
                and finding['verdict'] == 'equivalent')
    except (OSError, ValueError, KeyError, TypeError, IndexError):
        return False


def checkpoint_path(batch, row):
    identity = hashlib.sha256((row['package'] + '\n' + row['source_sha256'] + '\n' +
                               candidate_sha(row)).encode()).hexdigest()
    return CHECKPOINT / batch.stem / (identity + '.json')


def checked_result(row, result):
    pairs = segments(row)
    finding = dict(package=row['package'], source_sha256=row['source_sha256'],
                   candidate_sha256=candidate_sha(row), segments=[
                       dict(index=i, pair_sha256=pair_hash(pairs[i]),
                            verdict=part['verdict'], reason=part['reason'])
                       for i, part in enumerate(result)])
    finding['verdict'] = ('incorrect' if any(s['verdict'] == 'incorrect' for s in result) else
                          'uncertain' if any(s['verdict'] == 'uncertain' for s in result) else 'equivalent')
    return validate_row(row, finding)


def run(batch, *, max_groups=3):
    import subprocess
    from ddtp_build_debian_fallback import INDEX, verify_indexes
    from ddtp_legacy_review_batch import verify_sources
    from linta_ddtp_batch import LINTER
    if not re.fullmatch(r'DDTP-legacy-independent-\d{3}\.json', batch.name):
        raise ValueError('Not a prepared legacy batch')
    qa_path = batch.with_name(batch.stem + '-alla-granskningar.json')
    manifest_path = batch.with_suffix('.manifest.json')
    manifest = json.loads(manifest_path.read_text())
    qa = json.loads(qa_path.read_text())
    revision = subprocess.check_output(['git', '-C', str(LINTER.parent),
                                        'rev-parse', 'HEAD'], text=True).strip()
    if (manifest.get('batch_sha256') != digest(batch)
            or qa.get('batch_sha256') != digest(batch)
            or qa.get('linter_revision') != revision
            or qa.get('all_five_reports_current') != len(json.loads(batch.read_text()))
            or set(qa.get('tools', [])) != {'svlang', 'hunspell-sv', 'swedish-tm',
                                            'l10n-lint', 'swedish-foss-terminology'}):
        raise ValueError('Stale prepared five-tool batch')
    rows = json.loads(batch.read_text())
    verify_indexes()
    verify_sources(rows)
    human_path = ROOT / ('malin-independent-legacy-' + batch.stem[-3:] + '.json')
    if human_path.exists():
        return 0  # Human independent review takes precedence.
    report_path = ROOT / ('model-local-legacy-' + batch.stem[-3:] + '.json')
    if report_path.exists():
        validate_report(batch, qa_path, report_path)
        return 0
    pending = []
    for row in rows:
        path = checkpoint_path(batch, row)
        if path.exists():
            saved = json.loads(path.read_text())
            if (saved.get('batch_sha256') == digest(batch)
                    and saved.get('qa_sha256') == digest(qa_path)):
                validate_row(row, saved['finding'])
                continue
            raise ValueError('Stale checkpoint: ' + row['package'])
        pending.append((row.get('popcon_rank', 999999),
                        ('malin', row['package'], row['source_sha256'], candidate_sha(row)), row))
    groups = comparison_groups(pending, max_rows=3)
    if groups and (os.environ.get('DDTP_MODEL_URL') !=
                   'http://127.0.0.1:8081/v1/chat/completions'
                   or os.environ.get('DDTP_MODEL_LOCK') !=
                   str(Path(__file__).resolve().with_name('.ddtp-model-malin-inference.lock'))
                   or os.environ.get('DDTP_MODEL_PRIORITY') != 'background'):
        raise ValueError('Legacy model worker requires isolated 8081 background environment')
    for group in groups[:max_groups]:
        results, errors = compare_group_resilient(group)
        for _, key, row in group:
            if key in errors or key not in results:
                continue
            if human_path.exists():
                return 0  # Human report arrived during the bounded inference.
            finding = checked_result(row, results[key])
            atomic_json(checkpoint_path(batch, row), dict(batch_sha256=digest(batch),
                        qa_sha256=digest(qa_path), finding=finding, timestamp=time.time()))
    gathered = []
    for row in rows:
        path = checkpoint_path(batch, row)
        if not path.exists():
            return sum(checkpoint_path(batch, r).exists() for r in rows)
        saved = json.loads(path.read_text())
        if (saved.get('batch_sha256') != digest(batch)
                or saved.get('qa_sha256') != digest(qa_path)):
            raise ValueError('Stale checkpoint: ' + row['package'])
        gathered.append(validate_row(row, saved['finding']))
    report = dict(reviewer_kind='local_model', model=MODEL,
                  independent_account_review=False,
                  scope='Local model comparison only; no human or DDTSS account review',
                  batch=batch.name, batch_sha256=digest(batch), qa_report=qa_path.name,
                  qa_sha256=digest(qa_path), signed_source_verified=True,
                  signed_release_sha256=digest(INDEX / 'InRelease'),
                  timestamp=time.time(), rows=gathered)
    if human_path.exists():
        return 0
    atomic_json(report_path, report)
    validate_report(batch, qa_path, report_path)
    return len(gathered)


def main():
    import argparse
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('batch', type=Path)
    ap.add_argument('--max-groups', type=int, default=3)
    args = ap.parse_args()
    if not 1 <= args.max_groups <= 10: ap.error('max-groups must be 1..10')
    with (ROOT / '.ddtp-legacy-model-review.lock').open('a') as lock:
        try: fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError: return
        print('Compared or checkpointed', run(args.batch, max_groups=args.max_groups))


if __name__ == '__main__': main()
