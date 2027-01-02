#!/usr/bin/env python3
"""Submit a single verified signed-release correction via DDTSS's documented form.

Dry-run by default. Never retry a recorded attempt or replace pending work.
"""
import argparse
import fcntl
import hashlib
import json
import time
from pathlib import Path
from ddtp_queue_correct_worker import dc, candidate_sha, sha, append
from ddtp_queue_review_corrected import public_exact
from ddtp_send_parallel import verify_description, submit_new, source_form_matches
from ddtp_server_format import format_equivalent
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_write_gate import paced_write
from ddtp_signed_write_history import blocks_write

ROOT = Path(__file__).resolve().parent
LOG = ROOT / 'DDTP-signed-force-submissions.jsonl'
BASE = 'https://ddtp.debian.org/ddtss/index.cgi/sv'

def verify_signed_present_comparison(row, batch):
    """Require both complete local passes for the signed-present correction batch."""
    from ddtp_model_account_review import MODEL, segments
    proof = json.loads(batch.with_name(batch.stem + '-semantic.json').read_text())
    match, = (r for r in proof['rows'] if r.get('package') == row['package'])
    if (proof.get('batch_sha256') != hashlib.sha256(batch.read_bytes()).hexdigest()
        or match.get('status') != 'compared' or match.get('model') != MODEL
        or match.get('source_sha256') != row['source_sha256']
        or match.get('candidate_sha256') != candidate_sha(row)
        or candidate_sha(match['item']) != candidate_sha(row)
        or sha(match['item']['original_short'], match['item']['original_long']) != row['source_sha256']):
        raise ValueError('Signed-present comparison differs')
    count = len(segments(row))
    for pass_name in ('first', 'second'):
        parts = match.get(pass_name, [])
        if (len(parts) != count or any(p.get('index') != i or p.get('verdict') != 'equivalent'
                                      or not p.get('reason') for i, p in enumerate(parts))):
            raise ValueError('Incomplete signed-present comparison')


def signed_previous(row, batch):
    """Resolve the signed predecessor and require the separate notify comparison."""
    import re
    local_review_match = re.fullmatch(r'DDTP-signed-qa-fixes-(\d{3})\.json', batch.name)
    if (local_review_match and int(local_review_match.group(1)) >= 580
        and (batch.parent / ('offline-review-signed-' + local_review_match.group(1) + '.json')).exists()):
        # This author is Malin. Require the separately attributed local review;
        # the ordinary live account review remains a distinct downstream step.
        from ddtp_verify_offline_signed import verify, digest
        from ddtp_signed_published_sources import signed_pairs
        from ddtp_build_debian_fallback import INDEX
        from ddtp_promote_signed_staging import current_revision
        pairs = signed_pairs()
        reviewed = verify(batch.parent, pairs, digest((INDEX / 'InRelease').read_bytes()),
                          current_revision(), batch.stem[-3:])
        if reviewed != row:
            raise ValueError('Signed row differs from independently reviewed draft')
        return pairs[row['description_md5']]
    match = re.fullmatch(r'DDTP-signed-qa-fixes-([0-9]{3})\.json', batch.name)
    if match and (558 <= int(match.group(1)) <= 567 or int(match.group(1)) >= 569):
        folder = batch.parent
        serial = batch.stem[-3:]
        proof = json.loads((folder/f'malin-independent-signed-{serial}.json').read_text())
        predecessor = json.loads((folder/f'signed-predecessor-proof-{serial}.json').read_text())
        report_path = folder/f'DDTP-signed-qa-fixes-{serial}-alla-granskningar.json'
        report = json.loads(report_path.read_text())
        identity = (row['package'], row['source_sha256'], candidate_sha(row))
        reviewed = [r for r in proof.get('rows', []) if
                    (r.get('package'),r.get('source_sha256'),r.get('candidate_sha256')) == identity]
        if (len(reviewed) != 1 or reviewed[0].get('verdict') != 'equivalent'
            or not reviewed[0].get('note') or proof.get('reviewer') != 'separate-agent-malin-role'
            or proof.get('scope') != 'local only; no DDTSS action'
            or proof.get('batch_sha256') != hashlib.sha256(batch.read_bytes()).hexdigest()
            or proof.get('qa_sha256') != hashlib.sha256(report_path.read_bytes()).hexdigest()
            or report.get('batch_sha256') != proof['batch_sha256']
            or report.get('total') != 1 or report.get('all_five_reports_current') != 1
            or report.get('lint_errors') or len(report.get('rows', [])) != 1
            or not report['rows'][0].get('all_five_reports_current')
            or report['rows'][0].get('lint_errors')
            or (int(serial) in (561, 562, 563, 564, 565, 567)
                and report['rows'][0].get('lint_warnings'))
            or (int(serial) >= 569 and (
                report['rows'][0].get('lint_warnings')
                or proof.get('signed_source_verified') is not True
                or not all(report['rows'][0].get('tools_current', {}).get(t) is True for t in
                           ('svlang','hunspell-sv','swedish-tm','l10n-lint','swedish-foss-terminology'))))
            or (serial == '566' and
                [(w.get('rule'), w.get('field')) for w in report['rows'][0].get('lint_warnings', [])]
                != [('number-range-dash', 'paragraph-3')])
            or (report['rows'][0].get('package'),report['rows'][0].get('source_sha256'),
                report['rows'][0].get('candidate_sha256')) != identity
            or any(predecessor.get(k) != row.get(k) for k in
                   ('package','description_md5','source_sha256','release_sha256',
                    'signed_previous_sha256','signed_inventory','signed_inventory_sha256'))):
            raise ValueError('Signed separate review, QA or predecessor differs')
        from ddtp_signed_published_sources import signed_pairs
        from ddtp_build_debian_fallback import INDEX
        old = signed_pairs()[row['description_md5']]
        if (hashlib.sha256((INDEX/'InRelease').read_bytes()).hexdigest() != row['release_sha256']
            or old['package'] != row['package']
            or candidate_sha(old) != row['signed_previous_sha256']
            or sha(old['original_short'],old['original_long']) != row['source_sha256']):
            raise ValueError('Signed predecessor changed')
        return old
    if batch.name in ('DDTP-signed-qa-fixes-036.json', 'DDTP-signed-qa-fixes-037.json'):
        verify_signed_present_comparison(row, batch)
    if batch.name in ('DDTP-signed-terminology-correction-002.json',
                      'DDTP-signed-terminology-correction-003.json',
                      'DDTP-signed-paragraph-unique-001.json'):
        import importlib
        module = ('ddtp_review_paragraph_unique_001' if batch.name == 'DDTP-signed-paragraph-unique-001.json'
                  else 'ddtp_review_terminology_correction_' + batch.stem[-3:])
        review = importlib.import_module(module)
        STEM, BATCH_HASH, NAMES = review.STEM, review.BATCH_HASH, review.NAMES
        from ddtp_signed_published_sources import signed_pairs
        from ddtp_build_debian_fallback import INDEX
        from ddtp_verify_signed_publications import text_key
        from ddtp_model_account_review import segments, MODEL
        proofs = json.loads((ROOT / (STEM + '-separate-review.json')).read_text())
        proof = next(p for p in proofs if p['package'] == row['package'])
        old = signed_pairs()[row['description_md5']]
        identity = sha(row['original_short'], row['original_long']), candidate_sha(row)
        parts = proof.get('segments', [])
        model_ok = (proof.get('status') == 'passed'
            and len(parts) == len(segments(row))
            and all(p.get('index') == i and p.get('verdict') == 'equivalent' and p.get('reason')
                    for i, p in enumerate(parts)))
        manual_ok = False
        if batch.name == 'DDTP-signed-terminology-correction-002.json' and row['package'] == 'libext2fs2t64':
            manual_path = ROOT / (STEM + '-manual-review.json')
            if manual_path.exists():
                manual = json.loads(manual_path.read_text())
                manual_ok = (manual.get('method') == 'local_assistant_source_comparison'
                    and manual.get('status') == 'passed' and bool(manual.get('notes'))
                    and manual.get('package') == row['package']
                    and (manual.get('source_sha256'), manual.get('candidate_sha256')) == identity
                    and manual.get('previous_candidate_sha256') == row.get('previous_candidate_sha256')
                    and manual.get('batch_sha256') == BATCH_HASH
                    and manual.get('model_proof_sha256') == hashlib.sha256(
                        (ROOT / (STEM + '-separate-review.json')).read_bytes()).hexdigest())
        if (row['package'] not in NAMES or not (model_ok or manual_ok)
            or proof.get('method') != 'separate_local_model_comparison' or proof.get('model') != MODEL
            or (proof.get('source_sha256'), proof.get('candidate_sha256')) != identity
            or proof.get('previous_candidate_sha256') != row.get('previous_candidate_sha256')
            or proof.get('description_md5') != row['description_md5']
            or proof.get('batch_sha256') != BATCH_HASH
            or hashlib.sha256(batch.read_bytes()).hexdigest() != BATCH_HASH
            or proof.get('release_sha256') != hashlib.sha256((INDEX / 'InRelease').read_bytes()).hexdigest()
            or old['package'] != row['package'] or candidate_sha(old) != row['previous_candidate_sha256']
            or text_key(old['original_short'], old['original_long']) !=
               text_key(row['original_short'], row['original_long'])):
            raise ValueError('Separate terminology review or signed predecessor differs')
        return old
    if batch.name == 'DDTP-signed-notify-correction-001.json':
        from ddtp_review_notify_correction import SOURCE, CANDIDATE, PREVIOUS, MD5, STEM
        from ddtp_signed_published_sources import signed_pairs
        from ddtp_build_debian_fallback import INDEX
        from ddtp_verify_signed_publications import text_key
        from ddtp_model_account_review import segments, MODEL
        proof = json.loads((ROOT / (STEM + '-separate-review.json')).read_text())
        old = signed_pairs()[MD5]
        if (row['package'] != 'libnotify4' or row['description_md5'] != MD5
            or row['source_sha256'] != SOURCE or candidate_sha(row) != CANDIDATE
            or row['previous_candidate_sha256'] != PREVIOUS
            or proof.get('status') != 'passed' or proof.get('method') != 'separate_local_model_comparison'
            or proof.get('model') != MODEL
            or len(proof.get('segments', [])) != len(segments(row))
            or any(s.get('index') != i or s.get('verdict') != 'equivalent' or not s.get('reason')
                   for i, s in enumerate(proof.get('segments', [])))
            or (proof.get('source_sha256'), proof.get('candidate_sha256'),
                proof.get('previous_candidate_sha256')) != (SOURCE, CANDIDATE, PREVIOUS)
            or proof.get('batch_sha256') != hashlib.sha256(batch.read_bytes()).hexdigest()
            or proof.get('release_sha256') != hashlib.sha256((INDEX / 'InRelease').read_bytes()).hexdigest()
            or old['package'] != row['package'] or candidate_sha(old) != PREVIOUS
            or text_key(old['original_short'], old['original_long']) !=
               text_key(row['original_short'], row['original_long'])):
            raise ValueError('Separate notify review or signed predecessor differs')
        return old
    inv = ROOT/'.ddtp-signed-qa'/row['release_sha256']/row['signed_inventory']
    data = inv.read_bytes()
    if hashlib.sha256(data).hexdigest() != row['signed_inventory_sha256']:
        raise ValueError('Signed inventory changed')
    return next(r for r in json.loads(data) if r['package'] == row['package'])


def pending_matches(page, row):
    """Compare the complete pending source and Swedish text to this revision."""
    from ddtp_queue_review_corrected import canon
    return (page.get('package') == row['package']
            and all(canon(page.get(field, '')) == canon(row[key])
                    for field, key in (('short_orig', 'original_short'),
                                       ('long_orig', 'original_long'),
                                       ('short_trans', 'candidate_short'),
                                       ('long_trans', 'candidate_long'))))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--batch', required=True)
    parser.add_argument('--package', required=True)
    parser.add_argument('--submit', action='store_true')
    args = parser.parse_args()
    if (args.batch not in ('DDTP-signed-notify-correction-001.json',
                           'DDTP-signed-terminology-correction-002.json',
                           'DDTP-signed-terminology-correction-003.json',
                           'DDTP-signed-paragraph-unique-001.json') and
        not __import__('re').fullmatch(r'DDTP-signed-qa-fixes-\d{3}\.json', args.batch)):
        raise ValueError('Invalid batch')
    batch = ROOT / args.batch
    raw = batch.read_bytes()
    qa = json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
    if qa['batch_sha256'] != hashlib.sha256(raw).hexdigest():
        raise ValueError('Stale QA')
    row = next(r for r in json.loads(raw) if r['package'] == args.package)
    check = next(r for r in qa['rows'] if r['package'] == args.package)
    old = signed_previous(row, batch)
    source = row['original_short']+' '+row['original_long']
    if (sha(row['original_short'],row['original_long']) != row['source_sha256']
        or old['source_sha256'] != row['source_sha256']
        or candidate_sha(old) != row.get('signed_previous_sha256', row.get('previous_candidate_sha256'))
        or candidate_sha(old) == candidate_sha(row)
        or check['candidate_sha256'] != candidate_sha(row)
        or check['source_sha256'] != row['source_sha256']
        or not check['all_five_reports_current'] or check['lint_errors']
        or requires_scope_review(row['original_short'],row['original_long'])
        or RISK.search(source) or structure_issues(row['original_long'],row['candidate_long'])
        or issues(row)):
        raise ValueError('Correction evidence differs')
    desc, published = verify_description(dict(row, description_id=None), delay=10,
                                         with_publication=True)
    if not published:
        raise ValueError('Previous revision is not published')
    if public_exact(args.package,row['original_short'],row['original_long'],
                    row['candidate_short'],row['candidate_long'],description_ids=[desc]):
        print('Already public', args.package)
        return
    if public_exact(args.package,row['original_short'],row['original_long'],
                    old['candidate_short'],old['candidate_long'],description_ids=[desc]) != desc:
        raise ValueError('Published previous revision differs')
    if not args.submit:
        print('Verified proposal', args.package, desc)
        return
    dc._XDG = Path.home()/'.config/ddtp-translate/accounts/yeager'
    client = dc.DDTSSClient('sv')
    if not client.is_logged_in('yeager'):
        raise ValueError('Yeager session unavailable')
    with (ROOT/'.ddtp-archive-yeager-submit.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        history = [json.loads(l) for l in LOG.read_text().splitlines()] if LOG.exists() else []
        if blocks_write(args.package, candidate_sha(row), history):
            raise ValueError('Previous attempt requires reconciliation')
        time.sleep(10)
        statuses = client.get_package_statuses()
        if any(r['package'] == args.package for r in statuses['pending_review']):
            page = client.get_review_page(args.package)
            if pending_matches(page, row):
                print('Exact correction already pending', args.package)
                return
            raise ValueError('Work already pending')
        if args.package in statuses['pending_translation']:
            raise ValueError('Work already pending')
        if batch.read_bytes() != raw:
            raise ValueError('Batch changed')
        base = dict(package=args.package,description_id=desc,source_sha256=row['source_sha256'],
                    candidate_sha256=candidate_sha(row),account='yeager')
        append(LOG,dict(base,status='attempt_started',timestamp=time.time()))
        try:
            status, body = paced_write(client._request,BASE+'/fetch',
                                       data={'package':str(desc),'force':'yes'})
            client._check_error(body)
            if status != 200 or 'Fetched' not in body or 'forreview/'+args.package in body:
                raise ValueError('Force fetch did not yield available translation')
            append(LOG,dict(base,status='fetched',timestamp=time.time()))
            submit_new(client,row,desc)
            time.sleep(2)
            page = client.get_review_page(args.package)
            if (page['owner'] != 'yeager'
                or not source_form_matches(page['short_orig'],row['original_short'])
                or not source_form_matches(page['long_orig'],row['original_long'])
                or not format_equivalent(page['short_trans'],page['long_trans'],
                                         row['candidate_short'],row['candidate_long'])):
                raise ValueError('Read-back differs')
        except Exception as exc:
            append(LOG,dict(base,status='needs_check',error=str(exc)[:160],timestamp=time.time()))
            raise
        append(LOG,dict(base,status='saved_verified',timestamp=time.time()))
        print('Saved and read back', args.package)


if __name__ == '__main__':
    main()
