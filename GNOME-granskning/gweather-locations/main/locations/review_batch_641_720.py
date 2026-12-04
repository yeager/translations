import csv, json, re
from datetime import datetime, timezone
from pathlib import Path
import polib

base = Path(__file__).parent
po_path = base / 'gweather-locations.main.sv.reviewed.po'
original_path = base / 'gweather-locations.main.sv.original.po'
p = polib.pofile(str(po_path))
original = polib.pofile(str(original_path))
entries = [e for e in p if not e.obsolete and (e.msgid or e.msgid_plural)]
original_entries = [e for e in original if not e.obsolete and (e.msgid or e.msgid_plural)]
assert len(entries) == len(original_entries) == 4927
changes = {
    650: ('Amundsen-Scott-stationen på Sydpolen', 'Stationsnamnet behåller egennamnet men använder svensk huvudterm. Samma station är redan översatt med tidszon som ”Amundsen-Scott-stationen på Sydpolen (nyzeeländsk tid)”.'),
    664: ('Neuquén', 'Återställer accenttecknet i den argentinska stadens officiella namn; källan har samma accent.'),
    680: ('Jerevan', 'Etablerad svensk exonym för Armeniens huvudstad; formen används även av Sveriges ambassad i Armenien och anges som undantag i Utrikes namnbok.'),
}
lines = po_path.read_text(encoding='utf-8').splitlines(keepends=True)
audits = []
new_translations = corrected = 0
for index in range(641, 721):
    entry = entries[index - 1]
    before = original_entries[index - 1].msgstr
    old = entry.msgstr
    if index in changes:
        target, note = changes[index]
        assert old != target, (index, old, target)
        status = 'Ny översättning' if old == entry.msgid else 'Rättad'
        if status == 'Ny översättning':
            new_translations += 1
        else:
            corrected += 1
        start = entry.linenum - 1
        end = entries[index].linenum - 1 if index < len(entries) else len(lines)
        hits = [j for j in range(start, end) if re.match(r'^msgstr\s+"', lines[j])]
        assert len(hits) == 1, (index, hits)
        lines[hits[0]] = f'msgstr {json.dumps(target, ensure_ascii=False)}\n'
    else:
        target = old
        note = 'Ort- eller regionnamnet kontrollerat mot POT-kommentar, upstream Locations.xml och manuellt kontrollerad TM; lokalt namn eller etablerad svensk form behålls.'
        status = 'Granskad – oförändrad'
    audits.append([str(index), entry.msgctxt or '', entry.msgid, old, target, status, note])

text = ''.join(lines)
text = re.sub(r'"PO-Revision-Date: [^"\\]*(?:\\n)"', lambda m: '"PO-Revision-Date: ' + datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M+0000') + '\\n"', text, count=1)
po_path.write_text(text, encoding='utf-8')
with (base / 'review-audit-2026-12-05.tsv').open('a', encoding='utf-8', newline='') as f:
    csv.writer(f, delimiter='\t', lineterminator='\n').writerows(audits)
report_path = base / 'review-changes.json'
report = json.loads(report_path.read_text(encoding='utf-8'))
indices = set(report['reviewed_entry_indices']) | set(range(641, 721))
report.update({
    'reviewed_entry_indices': sorted(indices),
    'reviewed_unique_entries': len(indices),
    'remaining_entries': 4927 - len(indices),
    'new_translations': report.get('new_translations', 0) + new_translations,
    'corrected_existing': report.get('corrected_existing', 0) + corrected,
    'updated': '2026-12-05',
})
report['batch_641_720'] = {
    'reviewed_rows': 80,
    'new_translations': new_translations,
    'corrected_existing': corrected,
    'changed_indices': list(changes),
    'tm_matches_checked_manually': True,
    'source': 'latest POT, upstream Locations.xml, manually checked Swedish TM and authoritative Swedish place-name guidance',
}
for index, (target, note) in changes.items():
    entry = entries[index - 1]
    report['changes'].append({
        'index': index, 'msgid': entry.msgid, 'context': entry.msgctxt or None,
        'old': entry.msgstr, 'new': target, 'reason': note, 'batch': '641-720',
    })
report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'reviewed_rows': 80, 'new_translations': new_translations, 'corrected_existing': corrected, 'reviewed_unique_entries': len(indices), 'remaining_entries': 4927-len(indices)}, ensure_ascii=False))
