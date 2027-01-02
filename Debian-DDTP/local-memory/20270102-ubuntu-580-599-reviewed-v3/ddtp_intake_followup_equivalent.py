#!/usr/bin/env python3
"""CAS-intake only independently equivalent, exact signed-source follow-up drafts.

Dry-run by default; --apply changes only the local offline queue.
"""
import argparse
import hashlib
import json
import re
from pathlib import Path

from ddtp_advisory_triage import triage
from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_offline_review import ROOT, connect
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_workbench_semantic_stage import source_held, revision_blocked, blocked_revisions

REVIEWS = (
    ROOT / 'malin-independent-ubuntu-followup-semantic-001.json',
    ROOT / 'malin-independent-offline-surface-followup-001.json',
    ROOT / 'malin-independent-ubuntu-followup-identifiers-002.json',
    ROOT / 'malin-independent-ubuntu-followup-geneimpacts-003.json',
    ROOT / 'malin-independent-ubuntu-followup-003-100-119.json',
    ROOT / 'malin-independent-ubuntu-reuse-003-corrected-100-119.json',
    ROOT / 'malin-independent-ubuntu-reuse-local-audit-003-corrected-120-139.json',
    ROOT / 'malin-independent-ubuntu-reuse-local-audit-003-corrected-120-139-followup.json',
    ROOT / 'malin-independent-ubuntu-reuse-003-corrected-140-159.json',
    ROOT / 'malin-independent-ubuntu-reuse-local-audit-003-corrected-160-179-v3.json',
) + tuple(path for path in (
    ROOT / 'malin-independent-ubuntu-reuse-local-audit-003-corrected-140-159-followup.json',
    ROOT / 'malin-independent-ubuntu-reuse-local-audit-003-corrected-160-179-v3-followup.json',
    ROOT / 'malin-independent-ubuntu-reuse-local-audit-003-corrected-160-179-tpp-followup-v2.json',
    ROOT / 'malin-independent-ubuntu-reuse-local-audit-003-corrected-180-199-v1.json',
    ROOT / 'malin-independent-ubuntu-reuse-local-audit-003-corrected-180-199-v1-followup.json',
    ROOT / 'malin-independent-ubuntu-reuse-local-audit-003-corrected-180-199-vectoroids-v2.json',
    ROOT / 'malin-independent-ubuntu-reuse-local-audit-003-corrected-200-219-v2.json',
    ROOT / 'malin-independent-ubuntu-reuse-local-audit-003-corrected-200-219-v3-followup.json',
    ROOT / 'malin-independent-ubuntu-reuse-local-audit-003-corrected-200-219-v4-followup.json',
    ROOT / 'malin-independent-ubuntu-reuse-local-audit-003-corrected-220-239-v2.json',
    ROOT / 'malin-independent-ubuntu-reuse-local-audit-003-corrected-220-239-v3-followup.json',
    ROOT / 'malin-independent-ubuntu-reuse-local-audit-003-amoebax-data-v4-followup.json',
    ROOT / 'malin-independent-ubuntu-reuse-local-audit-003-corrected-240-259-v1.json',
    ROOT / 'malin-independent-ubuntu-reuse-local-audit-003-corrected-240-259-v2-followup.json',
    ROOT / 'malin-independent-ubuntu-reuse-local-audit-003-corrected-260-279-v2.json',
    ROOT / 'malin-independent-ubuntu-reuse-local-audit-003-corrected-260-279-v3-followup.json',
    ROOT / 'malin-independent-ubuntu-reuse-003-corrected-280-299-v2.json',
    ROOT / 'malin-independent-ubuntu-reuse-003-corrected-300-319-v2.json',
    ROOT / 'malin-independent-ubuntu-reuse-003-hnb-followup-v3.json',
    ROOT / 'malin-independent-ubuntu-reuse-003-corrected-320-339-v1.json',
    ROOT / 'malin-independent-ubuntu-reuse-003-keymapper-followup-v2.json',
    ROOT / 'malin-independent-ubuntu-reuse-003-corrected-340-359-v4-clean.json',
    ROOT / 'malin-independent-ubuntu-reuse-003-libdbix-class-candy-perl-followup-v5.json',
    ROOT / 'malin-independent-ubuntu-reuse-003-corrected-360-379-v1.json',
    ROOT / 'malin-independent-ubuntu-reuse-003-libhawtbuf-java-followup-v2.json',
    ROOT / 'malin-independent-ubuntu-reuse-003-corrected-380-399-v1.json',
    ROOT / 'malin-independent-ubuntu-reuse-003-libmath-matrixreal-perl-followup-v2.json',
    ROOT / 'malin-independent-ubuntu-reuse-003-corrected-400-419-v2.json',
    ROOT / 'malin-independent-ubuntu-reuse-003-corrected-400-419-v3-followup.json',
    ROOT / 'malin-independent-ubuntu-reuse-003-corrected-420-439-v2.json',
    ROOT / 'malin-independent-ubuntu-reuse-003-corrected-440-459-v3.json',
    ROOT / 'malin-independent-ubuntu-reuse-003-corrected-460-479-v1.json',
    ROOT / 'malin-independent-ubuntu-reuse-003-corrected-480-499-v2.json',
    ROOT / 'malin-independent-ubuntu-reuse-003-extension-500-519-corrected-v1.json',
    ROOT / 'malin-independent-ubuntu-reuse-003-extension-500-519-followup-v2.json',
    ROOT / 'malin-independent-ubuntu-reuse-003-extension-520-539-corrected-v2.json',
    ROOT / 'malin-independent-ubuntu-reuse-003-extension-520-539-followup-v4.json',
    ROOT / 'malin-independent-ubuntu-reuse-003-extension-520-539-equivalent-followup-v1.json',
    ROOT / 'malin-independent-ubuntu-reuse-003-extension-540-559-corrected-v2.json',
    ROOT / 'malin-independent-ubuntu-reuse-003-extension-540-559-followup-v1.json',
    ROOT / 'malin-independent-ubuntu-reuse-003-extension-560-579-corrected-v2.json',
) if path.exists())
ORIGINAL_003 = ROOT / 'DDTP-ubuntu-reuse-local-audit-003.json'
STRICT_003 = {path.name for path in REVIEWS[3:]}


def discover_extensions(root=ROOT):
    """Find complete independently reviewed extension batches not yet listed."""
    pattern = re.compile(r'malin-independent-ubuntu-reuse-003-extension-(\d{3})-(\d{3})-(corrected-v\d+|followup-v\d+|equivalent-followup-v\d+)\.json\Z')
    for proof in sorted(root.glob('malin-independent-ubuntu-reuse-003-extension-*.json')):
        match = pattern.fullmatch(proof.name)
        if not match or proof in REVIEWS:
            continue
        stem = f'DDTP-ubuntu-reuse-local-audit-003-extension-{match[1]}-{match[2]}-{match[3]}'
        if all((root / (stem + suffix)).is_file() for suffix in
               ('.json', '-manifest.json', '-author.json', '-alla-granskningar.json')):
            yield proof

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def verified_rows(review_path):
    report = json.loads(review_path.read_text())
    batch = ROOT / report['batch']
    qa_path = ROOT / report['qa_report']
    qa = json.loads(qa_path.read_text())
    rows = json.loads(batch.read_text())
    manifest_path = batch.with_name(batch.stem + '-manifest.json')
    manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else None
    manifest_document = manifest if isinstance(manifest, dict) else {}
    if report['batch'] == 'DDTP-ubuntu-followup-geneimpacts-003.json':
        prior_path = REVIEWS[0]
        prior = json.loads(prior_path.read_text())
        if (prior.get('batch_sha256') != digest(ROOT / prior['batch'])
            or prior.get('qa_sha256') != digest(ROOT / prior['qa_report'])
            or prior.get('signed_source_verified') is not True):
            raise ValueError('Stale geneimpacts predecessor')
        previous = next((r for r in prior['rows'] if r['package'] == 'python3-geneimpacts'
                         and r.get('verdict') == 'incorrect'), None)
        if previous is None:
            raise ValueError('Missing incorrect predecessor proof')
        prior_row = next((r for r in json.loads((ROOT / prior['batch']).read_text())
                          if r['package'] == previous['package']), None)
        if (prior_row is None or prior_row['source_sha256'] != previous['source_sha256']
            or candidate_sha(prior_row) != previous['candidate_sha256']):
            raise ValueError('Stale geneimpacts predecessor row')
        manifest = [dict(package=previous['package'],
                         source_sha256=previous['source_sha256'],
                         old_candidate_sha256=previous['candidate_sha256'],
                         candidate_sha256=candidate_sha(rows[0]))]
    if isinstance(manifest, dict):
        if (manifest.get('source_batch_sha256') != digest(ROOT / manifest['source_batch'])
            or manifest.get('revised_batch_sha256') != digest(batch)):
            raise ValueError('Stale corrected manifest')
        originals = {r['package']: r for r in json.loads((ROOT / manifest['source_batch']).read_text())}
        for item in manifest['rows']:
            old = originals.get(item['package'])
            if (old is None or old['source_sha256'] != item['source_sha256']
                or candidate_sha(old) != item['original_candidate_sha256']):
                raise ValueError('Stale original predecessor row: ' + item['package'])
        manifest = [dict(package=r['package'], source_sha256=r['source_sha256'],
                         old_candidate_sha256=r['original_candidate_sha256'],
                         candidate_sha256=r['revised_candidate_sha256'])
                    for r in manifest['rows']]
    if (report.get('reviewer') != 'separate-agent-malin-role'
        or report.get('signed_source_verified') is not True
        or report.get('batch_sha256') != digest(batch)
        or report.get('qa_sha256') != digest(qa_path)
        or qa.get('batch_sha256') != digest(batch)
        or qa.get('total') != len(rows)
        or qa.get('all_five_reports_current') != len(rows)
        or len(rows) != len(report['rows']) or len(rows) != len(manifest)
        or len({r['package'] for r in rows}) != len(rows)):
        raise ValueError('Stale or incomplete follow-up proof')
    by_review = {r['package']: r for r in report['rows']}
    by_qa = {r['package']: r for r in qa['rows']}
    by_manifest = {r['package']: r for r in manifest}
    if any(len(d) != len(rows) for d in (by_review, by_qa, by_manifest)):
        raise ValueError('Duplicate or missing package proof')
    predecessor_proofs = {}
    predecessor_names = {
        'malin-independent-ubuntu-reuse-003-extension-540-559-followup-v1.json':
            (ROOT / 'malin-independent-ubuntu-reuse-003-extension-540-559-corrected-v2.json',),
        'malin-independent-ubuntu-reuse-003-extension-520-539-equivalent-followup-v1.json':
            (ROOT / 'malin-independent-ubuntu-reuse-003-extension-520-539-corrected-v2.json',),
        'malin-independent-ubuntu-reuse-003-extension-520-539-followup-v4.json':
            (ROOT / 'malin-independent-ubuntu-reuse-003-extension-520-539-corrected-v2.json',),
        'malin-independent-ubuntu-reuse-003-extension-500-519-followup-v2.json':
            (ROOT / 'malin-independent-ubuntu-reuse-003-extension-500-519-corrected-v1.json',),
        'malin-independent-ubuntu-followup-identifiers-002.json': REVIEWS[:2],
        'malin-independent-ubuntu-followup-geneimpacts-003.json': (REVIEWS[0],),
        'malin-independent-ubuntu-followup-003-100-119.json': (REVIEWS[5],),
        'malin-independent-ubuntu-reuse-local-audit-003-corrected-120-139-followup.json': (REVIEWS[6],),
        'malin-independent-ubuntu-reuse-local-audit-003-corrected-140-159-followup.json': (REVIEWS[8],),
        'malin-independent-ubuntu-reuse-local-audit-003-corrected-160-179-v3-followup.json':
            (ROOT / 'malin-independent-ubuntu-reuse-local-audit-003-corrected-160-179-v3.json',),
        'malin-independent-ubuntu-reuse-local-audit-003-corrected-160-179-tpp-followup-v2.json':
            (ROOT / 'malin-independent-ubuntu-reuse-local-audit-003-corrected-160-179-v3-followup.json',),
        'malin-independent-ubuntu-reuse-local-audit-003-corrected-180-199-v1-followup.json':
            (ROOT / 'malin-independent-ubuntu-reuse-local-audit-003-corrected-180-199-v1.json',),
        'malin-independent-ubuntu-reuse-local-audit-003-corrected-180-199-vectoroids-v2.json':
            (ROOT / 'malin-independent-ubuntu-reuse-local-audit-003-corrected-180-199-v1-followup.json',),
        'malin-independent-ubuntu-reuse-local-audit-003-corrected-200-219-v3-followup.json':
            (ROOT / 'malin-independent-ubuntu-reuse-local-audit-003-corrected-200-219-v2.json',),
        'malin-independent-ubuntu-reuse-local-audit-003-corrected-200-219-v4-followup.json':
            (ROOT / 'malin-independent-ubuntu-reuse-local-audit-003-corrected-200-219-v3-followup.json',),
        'malin-independent-ubuntu-reuse-local-audit-003-corrected-220-239-v3-followup.json':
            (ROOT / 'malin-independent-ubuntu-reuse-local-audit-003-corrected-220-239-v2.json',),
        'malin-independent-ubuntu-reuse-local-audit-003-amoebax-data-v4-followup.json':
            (ROOT / 'malin-independent-ubuntu-reuse-local-audit-003-corrected-220-239-v3-followup.json',),
        'malin-independent-ubuntu-reuse-local-audit-003-corrected-240-259-v2-followup.json':
            (ROOT / 'malin-independent-ubuntu-reuse-local-audit-003-corrected-240-259-v1.json',),
        'malin-independent-ubuntu-reuse-local-audit-003-corrected-260-279-v3-followup.json':
            (ROOT / 'malin-independent-ubuntu-reuse-local-audit-003-corrected-260-279-v2.json',),
        'malin-independent-ubuntu-reuse-003-hnb-followup-v3.json':
            (ROOT / 'malin-independent-ubuntu-reuse-003-corrected-300-319-v2.json',),
        'malin-independent-ubuntu-reuse-003-keymapper-followup-v2.json':
            (ROOT / 'malin-independent-ubuntu-reuse-003-corrected-320-339-v1.json',),
        'malin-independent-ubuntu-reuse-003-libdbix-class-candy-perl-followup-v5.json':
            (ROOT / 'malin-independent-ubuntu-reuse-003-corrected-340-359-v4-clean.json',),
        'malin-independent-ubuntu-reuse-003-libhawtbuf-java-followup-v2.json':
            (ROOT / 'malin-independent-ubuntu-reuse-003-corrected-360-379-v1.json',),
        'malin-independent-ubuntu-reuse-003-libmath-matrixreal-perl-followup-v2.json':
            (ROOT / 'malin-independent-ubuntu-reuse-003-corrected-380-399-v1.json',),
        'malin-independent-ubuntu-reuse-003-corrected-400-419-v3-followup.json':
            (ROOT / 'malin-independent-ubuntu-reuse-003-corrected-400-419-v2.json',),
    }
    if review_path.name in predecessor_names:
        for prior_path in predecessor_names[review_path.name]:
            prior = json.loads(prior_path.read_text())
            prior_batch = ROOT / prior['batch']
            prior_qa = ROOT / prior['qa_report']
            if (prior.get('batch_sha256') != digest(prior_batch)
                or prior.get('qa_sha256') != digest(prior_qa)
                or prior.get('signed_source_verified') is not True):
                raise ValueError('Stale predecessor proof')
            for finding in prior['rows']:
                if (finding.get('verdict') in ('equivalent', 'incorrect')
                    or (review_path.name == 'malin-independent-ubuntu-reuse-003-extension-500-519-followup-v2.json'
                        and finding['package'] == 'ocamlformat' and finding.get('verdict') == 'uncertain')
                    or (review_path.name == 'malin-independent-ubuntu-reuse-003-extension-520-539-followup-v4.json'
                        and finding['package'] == 'pipsi' and finding.get('verdict') == 'uncertain')
                    or (review_path.name == 'malin-independent-ubuntu-reuse-003-extension-540-559-followup-v1.json'
                        and finding['package'] in ('python3-astroalign', 'python3-django-sass')
                        and finding.get('verdict') == 'uncertain')):
                    prior_row = next((r for r in json.loads(prior_batch.read_text())
                                      if r['package'] == finding['package']), None)
                    if (prior_row is None or prior_row['source_sha256'] != finding['source_sha256']
                        or candidate_sha(prior_row) != finding['candidate_sha256']):
                        raise ValueError('Stale predecessor row: ' + finding['package'])
                    predecessor_proofs[(finding['package'], finding['source_sha256'],
                                        finding['candidate_sha256'])] = finding['verdict']
    generic_followup = (review_path.name not in predecessor_names and
        re.fullmatch(r'malin-independent-ubuntu-reuse-003-extension-\d{3}-\d{3}-(?:followup|equivalent-followup)-v\d+\.json',
                     review_path.name))
    if generic_followup:
        prior_name = manifest_document.get('independent_review', '')
        if (Path(prior_name).name != prior_name
            or not re.fullmatch(r'malin-independent-ubuntu-reuse-003-extension-\d{3}-\d{3}-(?:corrected-v\d+|followup-v\d+|equivalent-followup-v\d+)\.json', prior_name)
            or digest(ROOT / prior_name) != manifest_document.get('independent_review_sha256')):
            raise ValueError('Invalid extension predecessor review')
        prior = json.loads((ROOT / prior_name).read_text())
        if (prior.get('reviewer') != 'separate-agent-malin-role'
            or prior.get('signed_source_verified') is not True
            or prior.get('batch') != manifest_document.get('source_batch')
            or prior.get('batch_sha256') != digest(ROOT / prior['batch'])
            or prior.get('qa_sha256') != digest(ROOT / prior['qa_report'])):
            raise ValueError('Stale extension predecessor review')
        prior_rows = {r['package']: r for r in json.loads((ROOT / prior['batch']).read_text())}
        for finding in prior['rows']:
            previous = prior_rows.get(finding['package'])
            if (previous is None or finding.get('verdict') not in ('equivalent', 'incorrect', 'uncertain')
                or previous['source_sha256'] != finding.get('source_sha256')
                or candidate_sha(previous) != finding.get('candidate_sha256')):
                raise ValueError('Invalid extension predecessor row')
            predecessor_proofs[(finding['package'], finding['source_sha256'],
                                finding['candidate_sha256'])] = finding['verdict']
    if manifest_document.get('predecessor_batch'):
        predecessor_batch = manifest_document['predecessor_batch']
        if (Path(predecessor_batch).name != predecessor_batch or
            not re.fullmatch(r'DDTP-ubuntu-reuse-local-audit-003-extension-\d{3}-\d{3}-corrected-v\d+\.json', predecessor_batch)
            or digest(ROOT / predecessor_batch) != manifest_document.get('predecessor_sha256')):
            raise ValueError('Stale extension revision predecessor')
        prior_name = predecessor_batch.replace('DDTP-ubuntu-reuse-local-audit-003-',
                                                'malin-independent-ubuntu-reuse-003-', 1)
        prior = json.loads((ROOT / prior_name).read_text())
        if (prior.get('reviewer') != 'separate-agent-malin-role'
            or prior.get('signed_source_verified') is not True
            or prior.get('batch') != predecessor_batch
            or prior.get('batch_sha256') != digest(ROOT / predecessor_batch)
            or prior.get('qa_sha256') != digest(ROOT / prior['qa_report'])):
            raise ValueError('Stale extension revision review')
        previous_rows = {r['package']: r for r in json.loads((ROOT / predecessor_batch).read_text())}
        previous_findings = {r['package']: r for r in prior['rows']}
        for row in rows:
            previous = previous_rows.get(row['package'])
            finding = previous_findings.get(row['package'])
            if (not previous or not finding or previous['source_sha256'] != row['source_sha256']
                or finding.get('source_sha256') != row['source_sha256']
                or finding.get('candidate_sha256') != candidate_sha(previous)
                or finding.get('verdict') not in ('equivalent', 'incorrect', 'uncertain')
                or (candidate_sha(previous) != candidate_sha(row) and finding['verdict'] == 'equivalent')):
                raise ValueError('Unverified extension revision: ' + row['package'])
    for row in rows:
        name = row['package']
        source = sha(row['original_short'], row['original_long'])
        candidate = candidate_sha(row)
        finding, check, item = by_review[name], by_qa[name], by_manifest[name]
        if (row['source_sha256'] != source
            or finding.get('source_sha256') != source
            or finding.get('candidate_sha256') != candidate
            or check.get('source_sha256') != source
            or check.get('candidate_sha256') != candidate
            or not check.get('all_five_reports_current')
            or check.get('lint_errors') or check.get('lint_warnings')
            or (item.get('source_sha256'), item.get('candidate_sha256')) != (source, candidate)
            or not item.get('old_candidate_sha256')):
            raise ValueError('Revision or five-tool QA mismatch: ' + name)
        if review_path.name in predecessor_names:
            required = ('incorrect' if review_path.name != 'malin-independent-ubuntu-followup-identifiers-002.json'
                        else 'equivalent')
            if review_path.name == 'malin-independent-ubuntu-reuse-003-extension-500-519-followup-v2.json':
                required = {'ocamlformat': 'uncertain', 'osmo-mgw': 'incorrect'}.get(name)
            if review_path.name == 'malin-independent-ubuntu-reuse-003-extension-520-539-followup-v4.json':
                required = {'phpab': 'incorrect', 'pike8.0-core': 'incorrect', 'pipsi': 'uncertain',
                            'planarity': 'incorrect', 'pyqt5.qsci-dev': 'incorrect'}.get(name)
            if review_path.name == 'malin-independent-ubuntu-reuse-003-extension-540-559-followup-v1.json':
                required = {'python3-astroalign': 'uncertain', 'python3-django-sass': 'uncertain',
                            'python3-flake8-builtins': 'incorrect'}.get(name)
            if review_path.name == 'malin-independent-ubuntu-reuse-003-extension-520-539-equivalent-followup-v1.json':
                required = 'equivalent' if name in ('php-dragonmantank-cron-expression', 'pong2') else None
            if not required or predecessor_proofs.get((name, source, item['old_candidate_sha256'])) != required:
                raise ValueError('Unverified predecessor chain: ' + name)
        if generic_followup and (name, source, item['old_candidate_sha256']) not in predecessor_proofs:
            raise ValueError('Unverified extension predecessor: ' + name)
        if finding.get('verdict') != 'equivalent' or not finding.get('note'):
            continue
        if (requires_scope_review(row['original_short'], row['original_long'])
            or RISK.search(row['original_short'] + ' ' + row['original_long'])
            or source_held(row) or revision_blocked(row, blocked_revisions())
            or structure_issues(row['original_long'], row['candidate_long'])
            or triage(row)['issues']):
            continue
        validate(dict(row, language_checked=True))
        yield row, report, review_path, batch, qa_path

def signed_keys():
    verify_indexes()
    result = set()
    for filename in ('Translation-en.xz', 'Translation-contrib-en.xz'):
        for md5, name, lines in descriptions(INDEX / filename):
            if lines and lines[0].startswith('Description-en: '):
                short = lines[0].split(': ', 1)[1]
                long = '\n'.join(lines[1:])
                if hashlib.md5((short + '\n' + long + '\n').encode()).hexdigest() == md5:
                    result.add((name, md5, short, long))
    return result

def plan(db, reviews=REVIEWS):
    signed = signed_keys()
    published = {md5 for md5, _, _ in descriptions(INDEX / 'Translation-sv.bz2')}
    original_003 = {r['package']: r for r in json.loads(ORIGINAL_003.read_text())}
    actions = []
    for review_path in reviews:
        extension = re.fullmatch(
            r'malin-independent-ubuntu-reuse-003-extension-\d{3}-\d{3}-(?:corrected-v\d+|followup-v\d+|equivalent-followup-v\d+)\.json',
            review_path.name)
        predecessor_rows = original_003
        if extension:
            report = json.loads(review_path.read_text())
            expected = review_path.name.removeprefix('malin-independent-ubuntu-reuse-003-').removesuffix('.json')
            if report.get('batch') != 'DDTP-ubuntu-reuse-local-audit-003-' + expected + '.json':
                raise ValueError('Extension review points to another batch')
            batch = ROOT / report['batch']
            manifest = json.loads(batch.with_name(batch.stem + '-manifest.json').read_text())
            if Path(manifest['source_batch']).name != manifest['source_batch']:
                raise ValueError('Invalid extension predecessor path')
            predecessor_rows = {r['package']: r for r in
                                json.loads((ROOT / manifest['source_batch']).read_text())}
        for row, report, proof_path, batch, qa_path in verified_rows(review_path):
            name, source, candidate = row['package'], row['source_sha256'], candidate_sha(row)
            if (name, row['description_md5'], row['original_short'], row['original_long']) not in signed:
                raise ValueError('Signed English differs: ' + name)
            if row['description_md5'] in published:
                actions.append(dict(package=name, action='already_published'))
                continue
            existing = db.execute("SELECT candidate,status FROM jobs WHERE package=? AND source=? AND status<>'superseded'",
                                  (name, source)).fetchall()
            same = db.execute('SELECT status FROM jobs WHERE package=? AND source=? AND candidate=?',
                              (name, source, candidate)).fetchone()
            if same:
                if any(old_candidate != candidate for old_candidate, _ in existing):
                    actions.append(dict(package=name, action='blocked_competing_revision',
                                        status=same[0]))
                else:
                    actions.append(dict(package=name, action='preserved', status=same[0]))
                continue
            if len(existing) > 1 or (existing and existing[0][1] not in ('needs_check', 'manual_required')):
                actions.append(dict(package=name, action='blocked_competing_revision'))
                continue
            if existing and (review_path.name in STRICT_003 or extension):
                original = predecessor_rows.get(name)
                if (original is None or original['source_sha256'] != source
                    or original['description_md5'] != row['description_md5']
                    or existing[0][0] != candidate_sha(original)):
                    actions.append(dict(package=name, action='blocked_unproved_predecessor'))
                    continue
            actions.append(dict(package=name, action='replace_held' if existing else 'insert',
                                source=source, candidate=candidate,
                                previous=existing[0][0] if existing else None,
                                row=row, review=proof_path, batch=batch, qa=qa_path))
    return actions

def apply_actions(db, actions):
    release = digest(INDEX / 'InRelease')
    db.execute('BEGIN IMMEDIATE')
    for action in actions:
        if action['action'] not in ('replace_held', 'insert'):
            continue
        row = action['row']
        if source_held(row) or revision_blocked(row, blocked_revisions()):
            raise RuntimeError('Revision became held: ' + row['package'])
        current = db.execute("SELECT candidate,status FROM jobs WHERE package=? AND source=? AND status<>'superseded'",
                             (row['package'], action['source'])).fetchall()
        expected = [(action['previous'], 'needs_check'), (action['previous'], 'manual_required')]
        if action['action'] == 'insert' and current:
            raise RuntimeError('Competing revision appeared: ' + row['package'])
        if action['action'] == 'replace_held' and (len(current) != 1 or current[0] not in expected):
            raise RuntimeError('Held predecessor changed: ' + row['package'])
        name, source, candidate = row['package'], action['source'], action['candidate']
        if action['action'] == 'replace_held':
            old = action['previous']
            changed = db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('needs_check','manual_required')",
                                 (name, source, old)).rowcount
            if changed != 1:
                raise RuntimeError('Held predecessor changed: ' + name)
        item = dict(row, language_checked=False, second_pass_checked=False,
                    live_source_checked=False, advisory_only=True,
                    separate_local_review_report=action['review'].name,
                    separate_local_review_sha256=digest(action['review']))
        db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,retry) VALUES(?,?,?,?,?,?,'qa_pending',0)",
                   (name, source, candidate, row['popcon_rank'], release,
                    json.dumps(item, ensure_ascii=False)))
    db.commit()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    db = connect()
    try:
        actions = plan(db)
        if args.apply:
            apply_actions(db, actions)
        for proof in discover_extensions():
            try:
                release = digest(INDEX / 'InRelease')
                extra = plan(db, reviews=(proof,))
                if digest(INDEX / 'InRelease') != release:
                    raise ValueError('Signed release changed during extension planning')
                if args.apply:
                    apply_actions(db, extra)
                actions.extend(extra)
            except (OSError, ValueError, KeyError, TypeError, RuntimeError) as exc:
                db.rollback()
                print('Deferred extension', proof.name, type(exc).__name__, file=__import__('sys').stderr)
        print(json.dumps([{k:v for k,v in a.items() if k not in ('row','review','batch','qa')}
                          for a in actions], ensure_ascii=False, indent=2))
    finally:
        db.close()

if __name__ == '__main__':
    main()
