#!/usr/bin/env python3
"""Prepare a source-compared Swedish translation of the live libaio description."""
import json
import time
from pathlib import Path

from ddtp_autonomous_intake import write_json
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_queue_correct_worker import sha
from ddtp_send_parallel import validate, verify_description
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

ROOT = Path(__file__).resolve().parent


def main():
    rows = json.loads((ROOT / 'DDTP-review-workbench-fallback-001.json').read_text())
    row = next(r for r in rows if r['package'] == 'libaio1t64')
    assert sha(row['original_short'], row['original_long']) == row['source_sha256']
    assert not requires_scope_review(row['original_short'], row['original_long'])
    assert not RISK.search(row['original_short'] + ' ' + row['original_long'])
    desc, published = verify_description(dict(row, description_id=None), delay=10,
                                         with_publication=True)
    if published:
        raise ValueError('Source already has a published Swedish translation')
    item = dict(row, description_id=desc,
        candidate_short='Delat bibliotek för åtkomst till Linuxkärnans asynkrona I/O',
        candidate_long=' Detta paket innehåller det delade biblioteket.\n .\n'
        ' Biblioteket gör det möjligt för program i användarutrymmet att använda\n'
        ' Linuxkärnans asynkrona I/O-systemanrop. De är viktiga för prestandan hos\n'
        ' databaser och andra avancerade program.',
        language_checked=True, second_pass_checked=True, live_source_checked=True,
        review_stage='yeager_local', checked_at=time.time(),
        review_note='Assistant source comparison preserved the shared library, asynchronous I/O system calls and performance context.')
    validate(item)
    assert not structure_issues(item['original_long'], item['candidate_long'])
    assert not issues(item)
    output = ROOT / 'DDTP-ranked-curated-libaio-001.json'
    if output.exists():
        raise FileExistsError(output)
    write_json(output, [item])
    print('Source checked', item['package'], desc)


if __name__ == '__main__':
    main()
