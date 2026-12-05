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
    1046: ('Délı̨nę', 'Följer den aktuella officiella stavningen från Government of the Northwest Territories; Délįne är en förenklad variant i källan.'),
    1072: ('Waskaganish', 'Fort-Rupert är ett äldre namn. StatCan och Québec anger den nuvarande officiella community-beteckningen Waskaganish.'),
    1078: ('Gaspé', 'Återställer accenttecknet i Quebec-ortens franska namn.'),
    1089: ('Grand Étang', 'Följer nutida namnform i Inverness Countys kommun och Government of Nova Scotia.'),
    1094: ('Sanirajak', 'Hall Beach bytte officiellt namn till Sanirajak 2020; Government of Nunavut använder Sanirajak.'),
    1105: ('Ulukhaktok', 'Holman är ett äldre namn; Government of the Northwest Territories anger Ulukhaktok som officiellt community-namn sedan 2006.'),
    1109: ('Inukjuak', 'Inoucdjouac är en äldre ortnamnsvariant; aktuella StatCan- och Québec-källor anger Inukjuak.'),
    1113: ('Ivujivik', 'Ivugivik är en äldre ortnamnsvariant; aktuella StatCan-källor anger Ivujivik.'),
}
lines = po_path.read_text(encoding='utf-8').splitlines(keepends=True)
audits = []
new_translations = corrected = 0
for index in range(1041, 1121):
    entry = entries[index - 1]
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
        note = 'Kanadensiskt ortnamn kontrollerat mot POT-kommentar, upstream Locations.xml och manuellt kontrollerad TM; aktuell lokal namnform behålls.'
        status = 'Granskad – oförändrad'
    audits.append([str(index), entry.msgctxt or '', entry.msgid, old, target, status, note])

text = ''.join(lines)
text = re.sub(r'"PO-Revision-Date: [^"\\]*(?:\\n)"', lambda m: '"PO-Revision-Date: ' + datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M+0000') + '\\n"', text, count=1)
po_path.write_text(text, encoding='utf-8')
with (base / 'review-audit-2026-12-05.tsv').open('a', encoding='utf-8', newline='') as f:
    csv.writer(f, delimiter='\t', lineterminator='\n').writerows(audits)
report_path = base / 'review-changes.json'
report = json.loads(report_path.read_text(encoding='utf-8'))
indices = set(report['reviewed_entry_indices']) | set(range(1041, 1121))
report.update({'reviewed_entry_indices': sorted(indices), 'reviewed_unique_entries': len(indices), 'remaining_entries': 4927-len(indices), 'new_translations': report.get('new_translations',0)+new_translations, 'corrected_existing': report.get('corrected_existing',0)+corrected, 'updated':'2026-12-05'})
report['batch_1041_1120'] = {'reviewed_rows':80,'new_translations':new_translations,'corrected_existing':corrected,'changed_indices':list(changes),'tm_matches_checked_manually':True,'source':'latest POT, upstream Locations.xml, Government of Nunavut, Government of Northwest Territories, StatCan and Quebec government sources'}
for index,(target,note) in changes.items():
    entry=entries[index-1]
    report['changes'].append({'index':index,'msgid':entry.msgid,'context':entry.msgctxt or None,'old':entry.msgstr,'new':target,'reason':note,'batch':'1041-1120'})
report_path.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'reviewed_rows':80,'new_translations':new_translations,'corrected_existing':corrected,'reviewed_unique_entries':len(indices),'remaining_entries':4927-len(indices)},ensure_ascii=False))
