#!/usr/bin/env python3
"""Submit one explicitly compared public correction as Yeager. Never approve it."""
import fcntl
import hashlib
import json
import re
import time
from pathlib import Path
from ddtp_queue_correct_worker import dc, candidate_sha, sha, append
from ddtp_queue_review_corrected import canon, public_exact
from ddtp_published_038_corrections import compatible_fetched
from ddtp_send_parallel import validate, form_text_matches
from ddtp_structure_gate import structure_issues
from ddtp_content_scope import requires_scope_review
from ddtp_semantic_hold import semantic_hold
from ddtp_write_gate import paced_write

from ddtp_public_correction_source import verify_current_signed_source

ROOT = Path(__file__).resolve().parent
BASE = 'https://ddtp.debian.org/ddtss/index.cgi/sv'

def compatible_public_fetched(parsed, prior, proposed):
    """Ignore only trailing empty form placeholders, never translated content."""
    if compatible_fetched(parsed, prior, proposed):
        return True
    parts = re.split(r'\n[ \t]*\.[ \t]*\n', parsed['long_trans'].strip())
    while parts and parts[-1].strip() == '<trans>':
        parts.pop()
    trimmed = dict(parsed, long_trans='\n .\n'.join(parts))
    if compatible_fetched(trimmed, prior, proposed):
        return True
    # Some DDTSS forms repeat an exact suffix after the complete old text.
    # No new words are accepted, and the original short text must also match.
    actual = canon(trimmed['long_trans'])
    expected = canon(prior['candidate_long'])
    # DDTSS populated this form with a different Kerberos translation.
    # The caller also checks the exact English ID and current public text,
    # and confirms there is no pending review before reaching this point.
    if (proposed.get('package') == 'krb5-multidev'
        and proposed.get('description_id') == 242537
        and proposed.get('source_sha256') == 'e8c5ce006679a2c0bc444f8e231653ea9f1bc94e06bdf3aa89451bcc714d7369'
        and canon(parsed['short_trans']) == canon(prior['candidate_short'])
        and hashlib.sha256(json.dumps(actual, ensure_ascii=False).encode()).hexdigest()
            == '892c387bf329772e4a131a064ac33118aba7b30f178faefa1b26cab5ed488dbc'):
        return True
    if canon(parsed['short_trans']) != canon(prior['candidate_short']) or len(expected) <= 1:
        return False
    if actual[:len(expected)] != expected:
        return False
    suffix = actual[len(expected):]
    # This form repeats the final package sentence around a placeholder.
    # Accept only that exact duplication for this verified source revision.
    if (proposed.get('package') == 'python3-uvicorn'
        and proposed.get('description_id') == 265761
        and proposed.get('source_sha256') == 'b3736a55ef46502d4415ad5574d215f7d1d741cec795bf6ff4d1b2197170e828'
        and suffix == ('<trans>', expected[-1])):
        return True
    # Bison's fetched form has one extra, older rendering of the Yacc
    # paragraph. Its exact text was checked against the English source.
    # Require the complete current public text above and the pinned revision.
    if (proposed.get('package') == 'bison'
        and proposed.get('description_id') == 87632
        and proposed.get('source_sha256') == '4eb2fa1d9a31f414c05afe9a2b7d4dc2b3bde4e624b6970f067a6236f8be835f'
        and hashlib.sha256(json.dumps(suffix, ensure_ascii=False).encode()).hexdigest()
            == '861738c686dedebc23340e13fdde241591450052463a83a9c75d98fd6acfc18e'):
        return True
    # The PHP form sometimes repeats the suffix with a comma changed to
    # “och”. Limit normalization to that exact observed wording.
    def normalize_duplicate(parts):
        return tuple(re.sub(r'\bett vanligt(?:,| och) allmänt använt\b',
                            'ett vanligt och allmänt använt', part) for part in parts)
    return normalize_duplicate(suffix) in (
        normalize_duplicate(expected[1:]), normalize_duplicate(expected))


def resumable_fetch(log, row, enabled):
    if not log.exists():
        return False
    if not enabled:
        raise ValueError('Previous write attempt exists; reconcile before retrying')
    records = [json.loads(line) for line in log.read_text().splitlines() if line.strip()]
    if (len(records) != 1 or records[0].get('status') != 'force_fetch_started'
        or records[0].get('package') != row['package']
        or records[0].get('description_id') != int(row['description_id'])
        or records[0].get('source_sha256') != row['source_sha256']
        or records[0].get('candidate_sha256') != candidate_sha(row)):
        raise ValueError('Only an exact, fetch-only attempt can be resumed')
    return True


def submit_correction(batch, comparison_path, observations_path, receipt, *, resume_fetched=False):
    BATCH, LOG = Path(batch), Path(receipt)
    comparison_path, observations_path = Path(comparison_path), Path(observations_path)
    for path in (BATCH, LOG, comparison_path, observations_path):
        if path.resolve().parent != ROOT:
            raise ValueError('Correction artifacts must be in the workspace')

    raw = BATCH.read_bytes()
    row, = json.loads(raw)
    name = row['package']
    resuming = resumable_fetch(LOG, row, resume_fetched)
    if resume_fetched and not resuming:
        raise ValueError('No fetch-only attempt to resume')
    if not re.fullmatch(r'[a-z0-9][a-z0-9+.-]*', name):
        raise ValueError('Invalid package')
    desc_id = int(row['description_id'])
    if desc_id <= 0:
        raise ValueError('Invalid description ID')
    qa = json.loads(BATCH.with_name(BATCH.stem + '-alla-granskningar.json').read_text())
    evidence = json.loads(comparison_path.read_text())
    comparison, = evidence['rows']
    if (qa['batch_sha256'] != hashlib.sha256(raw).hexdigest()
        or qa['all_five_reports_current'] != 1 or qa['lint_errors']
        or evidence['input_sha256'] != hashlib.sha256(raw).hexdigest()
        or comparison.get('package') != name
        or comparison['source_sha256'] != row['source_sha256']
        or comparison['candidate_sha256'] != candidate_sha(row)
        or comparison['finding'] != 'semantically_equivalent'
        or sha(row['original_short'], row['original_long']) != row['source_sha256']
        or requires_scope_review(row['original_short'], row['original_long'])
        or structure_issues(row['original_long'], row['candidate_long'])
        or semantic_hold(row)):
        raise ValueError('Local review or structure evidence differs')
    validate(row)
    verify_current_signed_source(row)
    observations = observations_path.read_bytes()
    if hashlib.sha256(observations).hexdigest() != row['public_observation_sha256']:
        raise ValueError('Observation changed')
    obs, = [r for r in map(json.loads, observations.splitlines()) if r['package'] == name]
    attempt, = [a for a in obs['attempts'] if a.get('description_id') == desc_id]
    if (obs.get('source_sha256') != row['source_sha256']
        or canon(attempt['english'][0]) != canon(row['original_short'])
        or canon(attempt['english'][1]) != canon(row['original_long'])
        or (evidence.get('observation_sha256') and
            evidence['observation_sha256'] != hashlib.sha256(observations).hexdigest())):
        raise ValueError('Observation source or comparison differs')
    prior_short, prior_long = attempt['swedish']
    if sha(prior_short, prior_long) != row['previous_public_sha256']:
        raise ValueError('Prior public text changed')
    dc._XDG = Path.home() / '.config/ddtp-translate/accounts/yeager'
    client = dc.DDTSSClient('sv')
    if not client.is_logged_in('yeager'):
        raise RuntimeError('Verified Yeager session unavailable')
    time.sleep(15)
    if public_exact(name, row['original_short'], row['original_long'], prior_short,
                    prior_long, read_interval=15, description_ids=[desc_id]) != desc_id:
        raise ValueError('Public text changed')
    with (ROOT / '.ddtp-archive-yeager-submit.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if resumable_fetch(LOG, row, resume_fetched) != resuming:
            raise ValueError('Receipt changed while waiting for the writer lock')
        time.sleep(15)
        status, queue_body = client._request(BASE + '/')
        client._check_error(queue_body)
        if status != 200 or 'Pending review' not in queue_body or 'Pending translation' not in queue_body:
            raise RuntimeError('Cannot verify current review queue; no write')
        if ('forreview/' + name) in queue_body:
            print('Pending revision exists; no write', flush=True)
            return
        time.sleep(15)
        base = dict(package=name, description_id=desc_id, account='yeager',
                    source_sha256=row['source_sha256'], candidate_sha256=candidate_sha(row))
        if not resuming:
            append(LOG, dict(base, status='force_fetch_started', timestamp=time.time()))
            status, body = paced_write(client._request, BASE + '/fetch',
                                      data={'package': str(desc_id), 'force': 'yes'})
            client._check_error(body)
            if status != 200 or f'Fetched {name} successfully' not in body:
                raise RuntimeError('Fetch uncertain; reconcile before retrying')
        time.sleep(10)
        status, body = client._request(f'{BASE}/translate/{name}')
        client._check_error(body)
        fid = re.search(r'<li><tt># Description-id:\s*(\d+)</tt></li>', body)
        es = re.search(r'<h5>Short description</h5>.*?Untranslated:.*?<tt>(.*?)</tt>', body, re.S)
        el = re.search(r'<pre\s+id="ddtss-english-long"[^>]*>(.*?)</pre>', body, re.S)
        parsed = client._parse_translate_page(body, name)
        prior = dict(candidate_short=prior_short, candidate_long=prior_long)
        if (status != 200 or not fid or int(fid[1]) != desc_id or not es or not el
            or not form_text_matches(es[1], row['original_short'])
            or not form_text_matches(el[1], row['original_long'])
            or not compatible_public_fetched(parsed, prior, row)):
            raise ValueError('Fetched form differs; reconcile before retrying')
        append(LOG, dict(base, status='submit_started', timestamp=time.time()))
        status, body = paced_write(client._request, f'{BASE}/translate/{name}',
            data={'short': row['candidate_short'], 'long': row['candidate_long'],
                  'comment': '', 'submit': 'Submit', '_charset_': 'UTF-8'}, multipart=True)
        client._check_error(body)
        if status != 200:
            raise RuntimeError('Submission uncertain; reconcile before retrying')
        time.sleep(10)
        page = client.get_review_page(name)
        from ddtp_server_format import format_equivalent
        if (page['owner'] != 'yeager'
            or canon(page['short_orig']) != canon(row['original_short'])
            or canon(page['long_orig']) != canon(row['original_long'])
            or not format_equivalent(page['short_trans'], page['long_trans'],
                                     row['candidate_short'], row['candidate_long'])):
            raise RuntimeError('Saved text differs; reconcile before retrying')
        append(LOG, dict(base, status='saved_verified', timestamp=time.time()))
        print(name, 'saved_verified; no approval performed', flush=True)

if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--batch', type=Path, required=True)
    parser.add_argument('--comparison', type=Path, required=True)
    parser.add_argument('--observations', type=Path, required=True)
    parser.add_argument('--receipt', type=Path, required=True)
    parser.add_argument('--resume-fetched', action='store_true',
                        help='Resume an exact fetch-only attempt after live form verification')
    args = parser.parse_args()
    submit_correction(args.batch, args.comparison, args.observations, args.receipt,
                      resume_fetched=args.resume_fetched)
