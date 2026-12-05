from pathlib import Path
import json, subprocess
import polib

b = Path(__file__).parent
pfile = b / 'gweather-locations.main.sv.reviewed.po'
po = polib.pofile(str(pfile))
active = [e for e in po if not e.obsolete and e.msgid]
fixes = {
    3132: ('Odesa', 'Odessa', 'Använde Isofs rekommenderade svenska stavning för den ukrainska staden.'),
    3154: ('Abu Zabi', 'Abu Dhabi', 'Använde den svenska namnformen enligt Utländska namn på svenska.'),
    3155: ('al-Ayn', "Al 'Ayn", 'Använde den svenska translittereringen enligt Utländska namn på svenska.'),
    3156: ('Fujayra', 'Al Fujayrah', 'Använde den svenska namnformen enligt Utländska namn på svenska.'),
    3158: ('Ras al-Khayma', "Ra's al Khaymah", 'Använde den svenska translittereringen enligt Utländska namn på svenska.'),
    3159: ('Sharja', 'Sharjah', 'Använde den svenska namnformen enligt Utländska namn på svenska.'),
}
changed = []
for i in range(3121, 3201):
    if i not in fixes:
        continue
    new, old, reason = fixes[i]
    e = active[i - 1]
    assert e.msgstr == old, (i, e.msgid, e.msgstr, old)
    e.msgstr = new
    changed.append({'index': i, 'msgid': e.msgid, 'context': e.msgctxt or None,
                    'old': old, 'new': new, 'reason': reason})
po.metadata['PO-Revision-Date'] = '2026-12-05 06:55+0000'
po.save(str(pfile))

rp = b / 'review-changes.json'
r = json.loads(rp.read_text())
r['reviewed_entry_indices'] = sorted(set(r['reviewed_entry_indices']) | set(range(3121, 3201)))
r['reviewed_unique_entries'] = 3200
r['remaining_entries'] = 4927 - 3200
r['corrected_existing'] += len(changed)
r['actual_changed_entries'] += len(changed)
r['changed_entries'] = r['actual_changed_entries']
r['changes'].extend([{**x, 'batch': '3121-3200'} for x in changed])
r['reviewed_ranges'].append({'start': 3121, 'end': 3200, 'status': 'radgranskad mot aktuell POT och upstream-data'})
r['batch_3121_3200'] = {
    'reviewed_rows': 80, 'new_translations': 0, 'corrected_existing': len(changed),
    'changed_indices': [x['index'] for x in changed], 'tm_exact_matches': 73,
    'tm_matches_reviewed_manually': True,
    'source': 'latest POT, upstream Locations.xml, Isof Swedish Ukrainian place names, EU Council Swedish place names'
}
r['updated'] = '2026-12-05'
rp.write_text(json.dumps(r, ensure_ascii=False, indent=2) + '\n')

with (b / 'gweather-locations.main.sv.review.diff').open('w', encoding='utf-8') as f:
    subprocess.run(['diff', '-u', '--label', 'original', '--label', 'reviewed',
                    str(b / 'gweather-locations.main.sv.original.po'), str(pfile)],
                   stdout=f, check=False)
with (b / 'review-audit-2026-12-05.tsv').open('a', encoding='utf-8') as f:
    for i in range(3121, 3201):
        e = active[i - 1]
        c = next((x for x in changed if x['index'] == i), None)
        if c:
            old, new, state, note = c['old'], c['new'], 'Korrigerad', c['reason']
        elif i == 3172:
            old = new = e.msgstr
            state = 'Granskad – källkommentar noteras'
            note = 'Namnet Butes behålls; upstream-kommentaren placerar punkten i England men upstream-koordinaten 49.7175, -2.2025 identifierar Butes på Alderney, Guernsey.'
        else:
            old = new = e.msgstr
            state = 'Granskad – oförändrad'
            note = 'Ortnamnet jämfört med aktuell POT, upstream-källfil, manuellt kontrollerad TM och namnform.'
        f.write(f'{i}\t{e.msgid}\t{old}\t{new}\t{state}\t{note}\n')
print(json.dumps({'batch': '3121-3200', 'reviewed_rows': 80,
                  'corrected_existing': len(changed), 'changes': changed,
                  'reviewed_total': 3200, 'remaining': 1727}, ensure_ascii=False, indent=2))
