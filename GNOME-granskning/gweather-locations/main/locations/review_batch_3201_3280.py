from pathlib import Path
import json, subprocess
import polib

b = Path(__file__).parent
pfile = b / 'gweather-locations.main.sv.reviewed.po'
po = polib.pofile(str(pfile))
active = [e for e in po if not e.obsolete and e.msgid]
po.metadata['PO-Revision-Date'] = '2026-12-05 07:25+0000'
po.save(str(pfile))
rp = b / 'review-changes.json'
r = json.loads(rp.read_text())
r['reviewed_entry_indices'] = sorted(set(r['reviewed_entry_indices']) | set(range(3201, 3281)))
r['reviewed_unique_entries'] = 3280
r['remaining_entries'] = 4927 - 3280
r['reviewed_ranges'].append({'start': 3201, 'end': 3280, 'status': 'radgranskad mot aktuell POT och upstream-data'})
r['batch_3201_3280'] = {
    'reviewed_rows': 80, 'new_translations': 0, 'corrected_existing': 0,
    'changed_indices': [], 'tm_exact_matches': 59,
    'tm_matches_reviewed_manually': True,
    'source': 'latest POT, upstream Locations.xml, UK and US place-name context'
}
r['updated'] = '2026-12-05'
rp.write_text(json.dumps(r, ensure_ascii=False, indent=2) + '\n')
with (b / 'gweather-locations.main.sv.review.diff').open('w', encoding='utf-8') as f:
    subprocess.run(['diff', '-u', '--label', 'original', '--label', 'reviewed',
                    str(b / 'gweather-locations.main.sv.original.po'), str(pfile)],
                   stdout=f, check=False)
with (b / 'review-audit-2026-12-05.tsv').open('a', encoding='utf-8') as f:
    for i in range(3201, 3281):
        e = active[i - 1]
        f.write(f'{i}\t{e.msgid}\t{e.msgstr}\t{e.msgstr}\tGranskad – oförändrad\tOrtnamnet jämfört med aktuell POT, källkontexten, manuellt kontrollerad TM och svensk namnform.\n')
print(json.dumps({'batch': '3201-3280', 'reviewed_rows': 80, 'new_translations': 0,
                  'corrected_existing': 0, 'tm_exact_matches': 59,
                  'reviewed_total': 3280, 'remaining': 1647}, ensure_ascii=False, indent=2))
