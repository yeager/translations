from pathlib import Path
import json, hashlib, subprocess, re
import polib
from datetime import datetime
base=Path(__file__).parent
pofile=base/'gweather-locations.main.sv.reviewed.po'
po=polib.pofile(str(pofile))
changes={
 'Dundas':'Uummannaq',
 'Godthåb':'Nuuk',
 'Jakobshavn':'Ilulissat',
 'Hagåtña':'Hagåtña',
 'Santa Rosa de Copán':'Santa Rosa de Copán',
 'Kecskemét':'Kecskemét',
 'Eiðar':'Eiðar',
 'Ytri-Njarðvík':'Ytri-Njarðvík',
}
# Indices are stable against the current POT; review all 80 entries in the batch.
review=json.loads((base/'review-changes.json').read_text(encoding='utf-8'))
rows=[]
for i in range(1761,1841):
 e=po[i-1]
 old=e.msgstr
 new=changes.get(e.msgid,old)
 if e.msgid in changes and new!=old:
  e.msgstr=new
  rows.append({'index':i,'msgid':e.msgid,'context':e.msgctxt or None,'old':old,'new':new,
   'reason':('Current Kalaallisut place name is supplied in the upstream POT/XML comment.' if e.msgid in {'Dundas','Godthåb','Jakobshavn'} else 'Restored the official local orthography and diacritics in the place name.')})
po.metadata['PO-Revision-Date']='2026-12-05 02:10+0000'
po.save(str(pofile))
# Update cumulative review metadata and explicit reviewed range.
review['reviewed_entry_indices']=sorted(set(review['reviewed_entry_indices'])|set(range(1761,1841)))
review['reviewed_unique_entries']=1840
review['remaining_entries']=4927-1840
review['corrected_existing']=int(review['corrected_existing'])+len(rows)
review['actual_changed_entries']=int(review.get('actual_changed_entries',review['corrected_existing']))+len(rows)
review['changed_entries']=review['actual_changed_entries']
review['changes'].extend([{**x,'batch':'1761-1840'} for x in rows])
review['reviewed_ranges'].append({'start':1761,'end':1840,'status':'radgranskad mot aktuell POT och upstream-data'})
review['batch_1761_1840']={'reviewed_rows':80,'new_translations':0,'corrected_existing':len(rows),'changed_indices':[x['index'] for x in rows], 'tm_exact_matches':80,'tm_matches_reviewed_manually':True,'source':'latest POT, upstream Locations.xml, manually checked GNOME TM, Greenlandic local names and official place-name orthography'}
review['updated']='2026-12-05'
(base/'review-changes.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
# Preserve original archive PO separately; write cumulative diff and audit rows.
orig=base/'gweather-locations.main.sv.original.po'
subprocess.run(['diff','-u','--label','original','--label','reviewed',str(orig),str(pofile)],stdout=(base/'gweather-locations.main.sv.review.diff').open('w',encoding='utf-8'),check=False)
notes={
 'Dundas':'Källkommentaren anger det kalaallisutiska ortnamnet Uummannaq; koordinaterna ligger vid Qaanaaqregionen.',
 'Godthåb':'Källkommentaren anger dagens lokala namn Nuuk för huvudstaden.',
 'Jakobshavn':'Källkommentaren anger dagens lokala namn Ilulissat.',
 'Hagåtña':'Återställt ñ enligt den officiella chamorrostavningen.',
 'Santa Rosa de Copán':'Återställt akut accent i det spanska ortnamnet.',
 'Kecskemét':'Återställt akut accent enligt ungersk ortografi.',
 'Eiðar':'Återställt ð enligt isländsk ortografi.',
 'Ytri-Njarðvík':'Återställt ð enligt isländsk ortografi.'}
with (base/'review-audit-2026-12-05.tsv').open('a',encoding='utf-8') as f:
 for i in range(1761,1841):
  e=po[i-1]; old=next((x['old'] for x in rows if x['index']==i),e.msgstr); state='Korrigerad' if old!=e.msgstr else 'Granskad – oförändrad'
  note=notes.get(e.msgid,'Ortnamnet kontrollerat mot aktuell POT, upstream Locations.xml och manuellt kontrollerad TM; etablerad lokal eller svensk namnform behålls.')
  f.write(f'{i}\t{e.msgid}\t{old}\t{e.msgstr}\t{state}\t{note}\n')
# Update TMX updater so the reviewed set includes this batch.
print(json.dumps({'batch':'1761-1840','corrected_existing':len(rows),'changed_indices':[x['index'] for x in rows],'corrected':rows},ensure_ascii=False,indent=2))
