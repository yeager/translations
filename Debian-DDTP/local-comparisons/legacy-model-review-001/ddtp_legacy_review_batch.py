#!/usr/bin/env python3
"""Export and bind independent local reviews of existing source-bound notes."""
import argparse
import hashlib
import json
import re
import time
from pathlib import Path

from ddtp_agent_review_evidence import verified_finding
from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
from ddtp_content_scope import requires_scope_review
from ddtp_current_description_index import package_index
from ddtp_local_translate import RISK
from ddtp_offline_review import ROOT, connect, source_held
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_structure_gate import structure_issues


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def evidence_digest(raw):
    return hashlib.sha256(raw.encode()).hexdigest()

def source_provenance(manifest, current_release):
    """Retain the original release while recording exact current-source verification."""
    original = manifest.get('release_sha256', '')
    if not all(isinstance(v,str) and re.fullmatch(r'[0-9a-f]{64}',v)
               for v in (original,current_release)):
        raise ValueError('Invalid signed release identity')
    return dict(original_release_sha256=original, verified_release_sha256=current_release)

def verify_sources(rows):
    """Compare exact English against the current signed index, even for older drafts."""
    verify_indexes()
    wanted = {(r['package'],r['description_md5']):r for r in rows}
    found = set()
    for filename in ('Translation-en.xz','Translation-contrib-en.xz'):
        for md5,name,lines in descriptions(INDEX/filename):
            row = wanted.get((name,md5))
            if not row or not lines or not lines[0].startswith('Description-en: '): continue
            short,long = lines[0].split(': ',1)[1],'\n'.join(lines[1:])
            if (short,long) == (row['original_short'],row['original_long']):
                found.add((name,md5))
    if found != set(wanted): raise ValueError('Signed English source changed')


def export(batch, limit):
    verify_indexes()
    from ddtp_offline_live_lookup import signed_swedish
    published = signed_swedish()
    current = package_index()
    release = digest(INDEX/'InRelease')
    db = connect()
    rows, manifest, seen = [], [], set()
    try:
        for name, source, candidate, raw, evidence in db.execute("""
            SELECT package,source,candidate,item,evidence FROM jobs
            WHERE status='assistant_compared' AND retry<=?
              AND json_valid(evidence) AND json_type(evidence,'$.manual_note')='text'
              AND json_type(evidence,'$.separate_local_comparison') IS NULL
            ORDER BY rank,package
        """, (time.time(),)):
            if name in seen: continue
            item, entry = json.loads(raw), json.loads(evidence)
            md5 = hashlib.md5((item['original_short']+'\n'+item['original_long']+'\n').encode()).hexdigest()
            if (md5 != item.get('description_md5') or md5 not in current.get(name,set())
                or md5 in published
                or sha(item['original_short'],item['original_long']) != source
                or candidate_sha(item) != candidate or entry.get('source_sha256') != source
                or entry.get('candidate_sha256') != candidate
                or not entry.get('manual_note','').strip() or not entry.get('compared_at')
                or (entry.get('item') or {}).get('source_sha256') != source
                or candidate_sha(entry['item']) != candidate
                or source_held(item) or requires_scope_review(item['original_short'],item['original_long'])
                or RISK.search(item['original_short']+' '+item['original_long'])
                or structure_issues(item['original_long'],item['candidate_long'])
                or entry.get('promotion_hold')):
                continue
            rows.append(dict(item, advisory_only=True))
            seen.add(name)
            manifest.append(dict(package=name,source_sha256=source,candidate_sha256=candidate,
                                 evidence_sha256=evidence_digest(evidence)))
            if len(rows) == limit: break
    finally: db.close()
    if not rows: raise ValueError('No eligible legacy comparisons')
    verify_sources(rows)
    if batch.exists(): raise ValueError('Batch already exists')
    batch.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
    batch.with_suffix('.manifest.json').write_text(json.dumps(dict(
        batch=batch.name,batch_sha256=digest(batch),release_sha256=release,rows=manifest),
        ensure_ascii=False,indent=2)+'\n')
    return len(rows)


def bind(batch, review, apply=False):
    from linta_ddtp_batch import LINTER
    from ddtp_offline_live_lookup import signed_swedish
    import subprocess
    manifest = json.loads(batch.with_suffix('.manifest.json').read_text())
    qa_path = batch.with_name(batch.stem+'-alla-granskningar.json')
    qa = json.loads(qa_path.read_text())
    report = json.loads(review.read_text())
    model_review = report.get('reviewer_kind') == 'local_model'
    if model_review:
        from ddtp_legacy_model_review import validate_report
        model_findings = validate_report(batch, qa_path, review)
    revision = subprocess.check_output(['git','-C',str(LINTER.parent),'rev-parse','HEAD'],text=True).strip()
    if (manifest['batch_sha256'] != digest(batch) or qa.get('batch_sha256') != digest(batch)
        or report.get('batch') != batch.name or report.get('qa_sha256') != digest(qa_path)
        or report.get('signed_source_verified') is not True
        or qa.get('linter_revision') != revision
        or set(qa.get('tools',[])) != {'svlang','hunspell-sv','swedish-tm','l10n-lint','swedish-foss-terminology'}):
        raise ValueError('Stale or incomplete review evidence')
    verify_indexes()
    provenance = source_provenance(manifest,digest(INDEX/'InRelease'))
    checks = {r['package']:r for r in qa['rows']}
    originals = {r['package']:r for r in json.loads(batch.read_text())}
    verify_sources(originals.values())
    published = signed_swedish()
    db = connect()
    count = 0
    try:
        db.execute('BEGIN IMMEDIATE')
        for row in manifest['rows']:
            name, source, candidate = (row[k] for k in ('package','source_sha256','candidate_sha256'))
            check, item = checks.get(name,{}), originals[name]
            if item.get('description_md5') in published:
                continue  # Existing Swedish requires a separate correction workflow.
            finding = (model_findings.get(name) if model_review else
                       verified_finding(review.name,digest(review),item,source,candidate))
            if (not finding
                or not check.get('all_five_reports_current') or check.get('lint_errors')
                or check.get('source_sha256') != source
                or check.get('candidate_sha256') != candidate):
                continue
            current = db.execute('SELECT item,evidence,status FROM jobs WHERE package=? AND source=? AND candidate=?',
                                 (name,source,candidate)).fetchone()
            if not current or current[2] != 'assistant_compared' or not current[1]: continue
            raw, evidence, status = current
            saved, entry = json.loads(raw), json.loads(evidence)
            if (evidence_digest(evidence) != row['evidence_sha256']
                or sha(saved['original_short'],saved['original_long']) != source
                or candidate_sha(saved) != candidate or entry.get('separate_local_comparison')
                or not entry.get('manual_note') or entry.get('source_sha256') != source
                or entry.get('candidate_sha256') != candidate
                or candidate_sha(entry['item']) != candidate):
                continue
            passed = finding['verdict'] == 'equivalent'
            qa_hold = bool(check.get('lint_warnings'))
            if qa_hold:
                entry['local_qa_hold'] = dict(report=qa_path.name, report_sha256=digest(qa_path),
                                              warnings=check['lint_warnings'])
            entry['separate_local_comparison'] = dict(
                method='separate_local_model' if model_review else 'separate_local_agent',
                report=review.name,report_sha256=digest(review),timestamp=time.time(),
                passed=passed,independent_account_review=False,
                **({'model':report['model'],'segments':finding['segments']}
                   if model_review else {}))
            entry['signed_source_revalidation'] = dict(provenance, checked_at=time.time())
            from ddtp_workbench_semantic_stage import comparison_metadata
            if passed and not comparison_metadata(entry)['second_pass_checked']: continue
            if apply:
                n = db.execute('UPDATE jobs SET evidence=?,status=?,retry=0 WHERE package=? AND source=? '
                    'AND candidate=? AND status=? AND item IS ? AND evidence IS ?',
                    (json.dumps(entry,ensure_ascii=False),'assistant_compared' if passed and not qa_hold else 'needs_check',
                     name,source,candidate,status,raw,evidence)).rowcount
                if n != 1: raise RuntimeError('Concurrent queue change')
            count += 1
        db.commit() if apply else db.rollback()
    except Exception:
        db.rollback()
        raise
    finally: db.close()
    return count


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('mode',choices=('export','bind'))
    ap.add_argument('batch',type=Path)
    ap.add_argument('--review',type=Path)
    ap.add_argument('--limit',type=int,default=10)
    ap.add_argument('--apply',action='store_true')
    args = ap.parse_args()
    if not 1 <= args.limit <= 50: ap.error('limit must be 1..50')
    print(export(args.batch,args.limit) if args.mode=='export' else bind(args.batch,args.review,args.apply))
