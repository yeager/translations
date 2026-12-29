#!/usr/bin/env python3
"""Read back saved signed corrections without voting or modifying DDTSS."""
import json
import time
from pathlib import Path
from ddtp_queue_correct_worker import dc, candidate_sha
from ddtp_send_parallel import source_form_matches
from ddtp_server_format import format_equivalent
from ddtp_autonomous_intake import write_json

ROOT = Path(__file__).resolve().parent


def main():
    dc._XDG = Path.home()/'.config/ddtp-translate/accounts/yeager'
    client = dc.DDTSSClient('sv')
    if not client.is_logged_in('yeager'):
        raise ValueError('Yeager session unavailable')
    rows = json.loads((ROOT/'DDTP-signed-qa-fixes-009.json').read_text())
    rows += json.loads((ROOT/'DDTP-signed-qa-fixes-010.json').read_text())
    statuses = client.get_package_statuses()
    pending = {r['package'] for r in statuses['pending_review']}
    results = []
    for row in rows:
        name = row['package']
        if name not in ('zlib1g','dash','libblkid1'):
            continue
        result = dict(package=name,candidate_sha256=candidate_sha(row),
                      source_sha256=row['source_sha256'],checked_at=time.time(),
                      listed_pending=name in pending,read_only=True)
        if name in pending:
            time.sleep(10)
            try:
                page = client.get_review_page(name)
                result.update(owner=page['owner'],
                    source_matches=(source_form_matches(page['short_orig'],row['original_short'])
                        and source_form_matches(page['long_orig'],row['original_long'])),
                    candidate_matches=format_equivalent(page['short_trans'],page['long_trans'],
                        row['candidate_short'],row['candidate_long']))
            except Exception as exc:
                result['error']=str(exc)[:160]
        results.append(result)
    write_json(ROOT/'DDTP-saved-corrections-live-check.json',results)
    print([(r['package'],r.get('listed_pending'),r.get('candidate_matches')) for r in results])


if __name__ == '__main__':
    main()
