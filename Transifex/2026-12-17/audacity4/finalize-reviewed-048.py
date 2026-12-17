import csv, json
from pathlib import Path

P = Path(__file__).parent
batch = json.loads((P / 'review-batch-048.json').read_text())
readback = json.loads((P / 'review-batch-048-readback.json').read_text())
assert readback['total'] == 50 and readback['confirmed'] == 50 and not readback['remaining_differences']
actual = {x['resource_string_id']: x for x in readback['records']}
reviewed = []
for row in batch:
    got = actual[row['resource_string_id']]
    assert got['source'] == row['source'] and got['target'] == row['target']
    obj = {k: v for k, v in row.items() if k not in ('queue_row', 'resource_row')}
    obj['review_status'] = 'reviewed-api-readback-confirmed'
    reviewed.append(obj)
(P / 'reviewed-rows-048.json').write_text(json.dumps(reviewed, ensure_ascii=False, indent=2) + '\n')
all_rows = json.loads((P / 'reviewed-rows-all.json').read_text())
ids = {x['resource_string_id'] for x in all_rows}
assert not any(x['resource_string_id'] in ids for x in reviewed)
all_rows.extend(reviewed)
(P / 'reviewed-rows-all.json').write_text(json.dumps(all_rows, ensure_ascii=False, indent=2) + '\n')
# Keep the full-form snapshot in sync with the API readback, including plural forms.
snapshot = json.loads((P / 'api-current.json').read_text())
by_id = {x['resource_string_id']: x for x in snapshot['rows']}
for rid, got in actual.items():
    by_id[rid]['target'] = got['target']
(P / 'api-current.json').write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + '\n')
progress = json.loads((P / 'review-progress.json').read_text())
progress['reviewed_rows'] = 4072
progress['remaining_rows'] = 346
progress['manual_rows_reviewed'] = 2402
progress['manual_remaining_rows'] = 346
progress['api_readback_confirmed_corrections'] = 727
progress['last_updated'] = '2026-12-17'
assert progress['reviewed_rows'] + progress['remaining_rows'] == progress['total_rows']
(P / 'review-progress.json').write_text(json.dumps(progress, ensure_ascii=False, indent=2) + '\n')
# Document the plural variants explicitly because the batch has one gettext plural entry.
plural = [{'row': x['row'], 'source': x['source'], 'target': x['target']} for x in reviewed if len(x['source']) > 1 or len(x['target']) > 1]
(P / 'plural-forms-048.json').write_text(json.dumps({'count': len(plural), 'records': plural}, ensure_ascii=False, indent=2) + '\n')
readme = (P / 'README.md').read_text()
readme = readme.replace('4022 have been reviewed and API-readback verified; 396 remain.', '4072 have been reviewed and API-readback verified; 346 remain.')
readme = readme.replace('plus 2352 individually reviewed rows.', 'plus 2402 individually reviewed rows.')
readme = readme.replace('Batches 001–047 are archived', 'Batches 001–048 are archived')
readme = readme.replace('checked with `l10n-lint` including `inconsistent-punctuation`, plus svlang and Hunspell.', 'checked with `l10n-lint` including `inconsistent-punctuation`, plus svlang and the reviewed Hunspell-SV dictionary. Batch 048 reviewed 50 rows and corrected 10 translations; all 50 were confirmed by API readback.')
(P / 'README.md').write_text(readme)
# Remove the temporary flattened live fetch; the canonical snapshot above retains every plural form.
(P / 'api-current-live.json').unlink(missing_ok=True)
print(json.dumps({'new_batch': len(reviewed), 'total_reviewed': len(all_rows), 'remaining': progress['remaining_rows'], 'corrections': progress['api_readback_confirmed_corrections'], 'plural_rows': len(plural)}))
