import json
from pathlib import Path
import polib
p=Path(__file__).parent
po_path=p/'evolution.gnome-51.sv.reviewed.po'
original_path=p/'evolution.gnome-51.sv.original.po'
pot_path=p/'pot-before-batch-22-2026-12-05.pot'
manifest_path=p/'row-review-progress.json'
po=polib.pofile(str(po_path)); original=polib.pofile(str(original_path)); pot=polib.pofile(str(pot_path))
manifest=json.loads(manifest_path.read_text())
rows=manifest['reviewed_keys']; by_index={r['po_index']:r for r in rows}
new_indices=[i for i in range(1762,1843) if i not in by_index]
if len(new_indices)!=80 or new_indices[0]!=1762 or new_indices[-1]!=1842:
    raise SystemExit(f'Unexpected selection: {new_indices[:3]} … {new_indices[-3:]} ({len(new_indices)})')
fixes={
1763:'Anger om deltagartypen ska visas',
1767:'Åsidosätt evenemangets färg. Om ingen färg anges används kalenderns färg.',
1768:'Åsidosätt memots färg. Om ingen färg anges används memolistans färg.',
1769:'Åsidosätt uppgiftens färg. Om ingen färg anges används uppgiftslistans färg.',
1795:'Detta evenemang _upprepas',
1811:'Detta evenemang innehåller upprepningar som Evolution inte kan redigera.',
1820:'%s före',
1821:'vid start',
1825:'Ange en egen förinställd tid:',
1837:'start',
1838:'slutet',
1841:'minuter',
1842:'timmar',
}
notes={
1763:'Replaced the awkward toggle boilerplate and unnecessary capitalization with a direct Swedish setting description.',
1767:'Rephrased the color fallback idiomatically and used the established Evolution term evenemang for a VEVENT calendar item.',
1768:'Rephrased the color fallback idiomatically while retaining the established memo terminology.',
1769:'Rephrased the color fallback idiomatically.',
1795:'Used evenemang for this generic VEVENT recurrence control, following the Evolution terminology list; retained the mnemonic on a Swedish letter used in the translated word.',
1811:'The source describes a generic VEVENT item; used evenemang and stated directly that Evolution cannot edit its recurrences.',
1820:'The source examples are time offsets (for example “15 minutes before”), for which före is the natural Swedish preposition.',
1821:'Used the concise calendar timing term “vid start”.',
1825:'Removed the clumsy “anpassad … till” construction and made this label introduce the custom preset controls.',
1837:'Used the established timing fragment “start” in the reminder controls.',
1838:'Used the established timing fragment “slutet” in the reminder controls.',
1841:'Corrected the unit to plural, matching the source context “every [y] minutes”.',
1842:'Corrected the unit to plural, matching the source context “every [y] hours”.',
}
for i,t in fixes.items(): po[i].msgstr=t
po.save(str(po_path))
for i in new_indices:
 e=po[i];o=original[i]
 corrected=e.msgstr!=o.msgstr or e.msgstr_plural!=o.msgstr_plural
 row={'msgid':pot[i].msgid,'msgctxt':pot[i].msgctxt or None,'po_index':i,'result':'corrected' if corrected else 'reviewed-no-change','reviewed_date':'2026-12-05','batch':'batch-22'}
 if i in notes:row['review_note']=notes[i]
 rows.append(row)
rows.sort(key=lambda r:r['po_index'])
manifest['reviewed_keys']=rows;manifest['reviewed_count']=len(rows);manifest['remaining_count']=len(pot)-len(rows)
corrected=sum(po[i].msgstr!=original[i].msgstr or po[i].msgstr_plural!=original[i].msgstr_plural for i in new_indices)
manifest.setdefault('batches',[]).append({'batch':'batch-22','range':'POT entries 1762–1842, excluding previously reviewed entry 1813','rows_reviewed':len(new_indices),'corrected':corrected,'reviewed_no_change':len(new_indices)-corrected,'already_reviewed_rows_skipped':[1813]})
manifest_path.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
print('Batch 22',len(new_indices),'rows;',corrected,'corrected;',len(new_indices)-corrected,'unchanged; progress',len(rows),'/',len(pot),'remaining',len(pot)-len(rows))
