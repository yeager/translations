import json, polib
from pathlib import Path
p=Path(__file__).parent
po_path=p/'evolution.gnome-51.sv.reviewed.po'
po=polib.pofile(str(po_path))
fix={
880:'Visa hemadress',
881:'Visa arbetsadress',
882:'Visa annan postadress',
889:'_Sortera som:',
894:'_Vill ta emot HTML-e-post',
901:'Ledig/upptagen:',
925:'_Dödsdatum:',
926:'Dödsdatum',
935:'Övriga uppgifter',
939:'_Delstat/län:',
639:'Anger om fältet ”Sortera som” ska ha formatet ”Förnamn Efternamn”',
640:'Ställ in fältet ”Sortera som” på ”Förnamn Efternamn” i stället för ”Efternamn, Förnamn”.',
1107:'Fältet ”Sortera som” får inte vara tomt',
4833:'_Sortera som',
}
old=polib.pofile(str(p/'evolution.gnome-51.sv.original.po'))
before={i:po[i].msgstr for i in fix}
for i,t in fix.items(): po[i].msgstr=t
po.save(str(po_path))
manifest_path=p/'row-review-progress.json'; m=json.loads(manifest_path.read_text())
rows=m['reviewed_keys']; by_index={r['po_index']:r for r in rows}
new_indices=[i for i in range(880,960) if i not in by_index]
for i in [1107,4833]:
 if i in by_index: raise SystemExit(f'Expected index {i} to be new')
 new_indices.append(i)
for i in new_indices:
 rows.append({'msgid':po[i].msgid,'msgctxt':po[i].msgctxt or None,'po_index':i,'result':'corrected' if po[i].msgstr!=old[i].msgstr else 'reviewed-no-change','reviewed_date':'2026-12-05','batch':'batch-12'})
for i in [639,640]:
 by_index[i]['rechecked_in_batch']='batch-12'
 by_index[i]['review_note']='Terminology harmonized after current source code confirmed that File under names the contact sort/display form.'
rows.sort(key=lambda r:r['po_index'])
m['reviewed_keys']=rows;m['reviewed_count']=len(rows);m['remaining_count']=6388-len(rows)
m.setdefault('batches',[]).append({'batch':'batch-12','range':'POT entries 880–959 plus linked File under rows 1107 and 4833','rows_reviewed':len(new_indices),'corrected':sum(po[i].msgstr!=old[i].msgstr for i in new_indices),'reviewed_no_change':sum(po[i].msgstr==old[i].msgstr for i in new_indices),'harmonized_previous_rows':[639,640]})
manifest_path.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
print('batch rows added',len(new_indices),'corrected',sum(po[i].msgstr!=old[i].msgstr for i in new_indices),'harmonized',2,'reviewed total',len(rows),'remaining',6388-len(rows))
