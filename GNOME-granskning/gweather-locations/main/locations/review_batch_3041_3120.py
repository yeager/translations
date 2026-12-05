from pathlib import Path
import json, subprocess
import polib

b = Path(__file__).parent
pfile = b / 'gweather-locations.main.sv.reviewed.po'
po = polib.pofile(str(pfile))
active = [e for e in po if not e.obsolete and e.msgid]
fixes = {
    3044: ('Gabès', 'Gabes', 'Återställde den etablerade accenten i det tunisiska ortnamnet.'),
    3060: ('Balıkesir', 'Balikesir', 'Återställde den turkiska ortstavningen.'),
    3061: ('Bandırma', 'Bandirma', 'Återställde den turkiska ortstavningen.'),
    3065: ('Çorlu', 'Corlu', 'Återställde den turkiska ortstavningen.'),
    3067: ('Diyarbakır', 'Diyarbakir', 'Återställde den turkiska ortstavningen.'),
    3069: ('Eskişehir', 'Eskisehir', 'Återställde den turkiska ortstavningen.'),
    3072: ('İzmir', 'Izmir', 'Återställde den lokala turkiska stavningen.'),
    3075: ('Kışlaköy', 'Kislakoy', 'Återställde turkiska tecken i det verifierade ortnamnet; platsen identifierades med koordinaterna i upstream-källan.'),
    3079: ('Nevşehir', 'Nevsehir', 'Återställde den turkiska ortstavningen.'),
    3084: ('Asjchabad', 'Ashgabat', 'Använde etablerad svensk namnform enligt Utländska namn på svenska.'),
    3118: ('Kyjiv', 'Kiev', 'Använde Isofs rekommenderade svenska translitterering Kyjiv.'),
}
changed = []
for i in range(3041, 3121):
    if i not in fixes:
        continue
    new, old, reason = fixes[i]
    e = active[i - 1]
    assert e.msgstr == old, (i, e.msgid, e.msgstr, old)
    e.msgstr = new
    changed.append({'index': i, 'msgid': e.msgid, 'context': e.msgctxt or None,
                    'old': old, 'new': new, 'reason': reason})
po.metadata['PO-Revision-Date'] = '2026-12-05 06:20+0000'
po.save(str(pfile))

rp = b / 'review-changes.json'
r = json.loads(rp.read_text())
r['reviewed_entry_indices'] = sorted(set(r['reviewed_entry_indices']) | set(range(3041, 3121)))
r['reviewed_unique_entries'] = 3120
r['remaining_entries'] = 4927 - 3120
r['corrected_existing'] += len(changed)
r['actual_changed_entries'] += len(changed)
r['changed_entries'] = r['actual_changed_entries']
r['changes'].extend([{**x, 'batch': '3041-3120'} for x in changed])
r['reviewed_ranges'].append({'start': 3041, 'end': 3120, 'status': 'radgranskad mot aktuell POT och upstream-data'})
r['batch_3041_3120'] = {
    'reviewed_rows': 80, 'new_translations': 0, 'corrected_existing': len(changed),
    'changed_indices': [x['index'] for x in changed], 'tm_exact_matches': 80,
    'tm_matches_reviewed_manually': True,
    'source': 'latest POT, upstream Locations.xml, Swedish and local place-name spelling'
}
r['updated'] = '2026-12-05'
rp.write_text(json.dumps(r, ensure_ascii=False, indent=2) + '\n')

with (b / 'gweather-locations.main.sv.review.diff').open('w', encoding='utf-8') as f:
    subprocess.run(['diff', '-u', '--label', 'original', '--label', 'reviewed',
                    str(b / 'gweather-locations.main.sv.original.po'), str(pfile)],
                   stdout=f, check=False)
with (b / 'review-audit-2026-12-05.tsv').open('a', encoding='utf-8') as f:
    for i in range(3041, 3121):
        e = active[i - 1]
        c = next((x for x in changed if x['index'] == i), None)
        if c:
            old, new, state, note = c['old'], c['new'], 'Korrigerad', c['reason']
        else:
            old = new = e.msgstr
            state = 'Granskad – oförändrad'
            note = 'Ortnamnet jämfört med aktuell POT, upstream-källfil, manuellt kontrollerad TM och namnform.'
        f.write(f'{i}\t{e.msgid}\t{old}\t{new}\t{state}\t{note}\n')
print(json.dumps({'batch': '3041-3120', 'reviewed_rows': 80,
                  'corrected_existing': len(changed), 'changes': changed,
                  'reviewed_total': 3120, 'remaining': 1807}, ensure_ascii=False, indent=2))
