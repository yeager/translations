import json
from pathlib import Path

P = Path(__file__).parent
batch = json.loads((P / 'review-batch-049.json').read_text())
readback = json.loads((P / 'review-batch-049-readback.json').read_text())
assert readback['total'] == 50 and readback['confirmed'] == 50 and not readback['remaining_differences']
actual = {x['resource_string_id']: x for x in readback['records']}
reviewed = []
for row in batch:
    got = actual[row['resource_string_id']]
    assert got['source'] == row['source'] and got['target'] == row['target']
    obj = {k: v for k, v in row.items() if k not in ('queue_row', 'resource_row')}
    obj['review_status'] = 'reviewed-api-readback-confirmed'
    reviewed.append(obj)
(P / 'reviewed-rows-049.json').write_text(json.dumps(reviewed, ensure_ascii=False, indent=2) + '\n')
all_rows = json.loads((P / 'reviewed-rows-all.json').read_text())
ids = {x['resource_string_id'] for x in all_rows}
assert not any(x['resource_string_id'] in ids for x in reviewed)
all_rows.extend(reviewed)
(P / 'reviewed-rows-all.json').write_text(json.dumps(all_rows, ensure_ascii=False, indent=2) + '\n')
snapshot = json.loads((P / 'api-current.json').read_text())
by_id = {x['resource_string_id']: x for x in snapshot['rows']}
for rid, got in actual.items():
    by_id[rid]['target'] = got['target']
(P / 'api-current.json').write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + '\n')
progress = json.loads((P / 'review-progress.json').read_text())
progress['reviewed_rows'] = 4122
progress['remaining_rows'] = 296
progress['manual_rows_reviewed'] = 2452
progress['manual_remaining_rows'] = 296
progress['api_readback_confirmed_corrections'] = 734
progress['last_updated'] = '2026-12-17'
assert progress['reviewed_rows'] + progress['remaining_rows'] == progress['total_rows']
(P / 'review-progress.json').write_text(json.dumps(progress, ensure_ascii=False, indent=2) + '\n')
plural = [{'row': x['row'], 'source': x['source'], 'target': x['target']} for x in reviewed if len(x['source']) > 1 or len(x['target']) > 1]
(P / 'plural-forms-049.json').write_text(json.dumps({'count': len(plural), 'records': plural}, ensure_ascii=False, indent=2) + '\n')
readme = (P / 'README.md').read_text()
readme = readme.replace('4072 have been reviewed and API-readback verified; 346 remain.', '4122 have been reviewed and API-readback verified; 296 remain.')
readme = readme.replace('plus 2402 individually reviewed rows.', 'plus 2452 individually reviewed rows.')
readme = readme.replace('Batches 001–048 are archived', 'Batches 001–049 are archived')
readme = readme.replace('Batch 048 reviewed 50 rows and corrected 10 translations; all 50 were confirmed by API readback.', 'Batch 048 reviewed 50 rows and corrected 10 translations; batch 049 reviewed 50 rows and corrected 7. All 100 rows were confirmed by API readback.')
(P / 'README.md').write_text(readme)
print(json.dumps({'new_batch': len(reviewed), 'total_reviewed': len(all_rows), 'remaining': progress['remaining_rows'], 'corrections': progress['api_readback_confirmed_corrections'], 'plural_rows': len(plural)}))
