#!/usr/bin/env python3
"""Read-only public recheck of the three saved signed corrections."""
import json
import time
from pathlib import Path
from ddtp_verify_public import public_description, difference_kind
from ddtp_queue_correct_worker import candidate_sha
from ddtp_autonomous_intake import write_json

ROOT = Path(__file__).resolve().parent

def main():
    rows = (json.loads((ROOT/'DDTP-signed-qa-fixes-009.json').read_text())
            + json.loads((ROOT/'DDTP-signed-qa-fixes-010.json').read_text()))
    ids = {r['package']: r['description_id'] for r in json.loads(
        (ROOT/'DDTP-saved-corrections-public-check.json').read_text())}
    out = []
    for row in rows:
        name = row['package']
        if name not in ids:
            continue
        if out:
            time.sleep(10)
        desc_id = ids[name]
        entry = dict(package=name, description_id=desc_id,
                     source_sha256=row['source_sha256'], candidate_sha256=candidate_sha(row),
                     checked_at=time.time(), read_only=True)
        try:
            url, short, long = public_description(name, desc_id)
            entry.update(public_exact=short is not None and difference_kind(
                short, long, row['candidate_short'], row['candidate_long']) == 'match', url=url)
        except Exception as exc:
            entry['error'] = str(exc)[:180]
        out.append(entry)
    write_json(ROOT/'DDTP-saved-corrections-public-recheck.json', out)
    print([(r['package'], r.get('public_exact'), r.get('error')) for r in out])

if __name__ == '__main__':
    main()
