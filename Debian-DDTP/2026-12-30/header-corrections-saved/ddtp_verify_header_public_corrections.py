#!/usr/bin/env python3
"""Read back saved header corrections and public text without reviewing or voting."""
import json
import time
from pathlib import Path
from ddtp_queue_correct_worker import dc, candidate_sha
from ddtp_send_parallel import source_form_matches
from ddtp_server_format import format_equivalent
from ddtp_verify_public import public_description, difference_kind
from ddtp_autonomous_intake import write_json

ROOT = Path(__file__).resolve().parent

def main():
    rows = json.loads((ROOT/'DDTP-header-public-corrections.json').read_text())
    saved = {r['package']:r for r in map(json.loads,
        (ROOT/'DDTP-header-public-submissions.jsonl').read_text().splitlines())
        if r['status']=='saved_verified'}
    dc._XDG = Path.home()/'.config/ddtp-translate/accounts/yeager'
    client = dc.DDTSSClient('sv')
    if not client.is_logged_in('yeager'):
        raise RuntimeError('Verified Yeager session unavailable')
    statuses = client.get_package_statuses()
    pending = {r['package'] for r in statuses['pending_review']}
    results = []
    for row in rows:
        name = row['package']
        if name not in saved or saved[name]['candidate_sha256'] != candidate_sha(row):
            continue
        result = dict(package=name,source_sha256=row['source_sha256'],
            candidate_sha256=candidate_sha(row),description_id=saved[name]['description_id'],
            pending_review=name in pending,read_only=True,checked_at=time.time())
        try:
            time.sleep(10)
            _, short, long = public_description(name,result['description_id'])
            result['public_exact'] = short is not None and difference_kind(
                short,long,row['candidate_short'],row['candidate_long']) == 'match'
            if name in pending:
                time.sleep(10)
                page = client.get_review_page(name)
                result.update(owner=page['owner'],
                    source_matches=source_form_matches(page['short_orig'],row['original_short'])
                    and source_form_matches(page['long_orig'],row['original_long']),
                    candidate_matches=format_equivalent(page['short_trans'],page['long_trans'],
                        row['candidate_short'],row['candidate_long']))
        except (OSError,ValueError,RuntimeError) as exc:
            result['error']=str(exc)[:160]
        results.append(result)
        write_json(ROOT/'DDTP-header-public-verification.json',results)
        print(name,result.get('pending_review'),result.get('public_exact'),flush=True)

if __name__ == '__main__':
    main()
