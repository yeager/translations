import csv, json
from pathlib import Path
import polib

base=Path(__file__).parent
po_path=base/'gweather-locations.main.sv.reviewed.po'
p=polib.pofile(str(po_path), wrapwidth=0)
entries=[e for e in p if not e.obsolete and (e.msgid or e.msgid_plural)]
assert len(entries)==4927
changes={
 ('Norfolk Island',None): ('Norfolkön','Källan avser ön i singular. Utrikes namnbok/etablerat svenskt namn: Norfolkön.'),
 ('Palestinian Territory',None): ('Palestina','Utrikes namnbok anger det aktuella svenska kortnamnet Palestina (PS).'),
 ('Saint Helena',None): ('Saint Helena','Svensk namnlista behåller det etablerade egennamnet Saint Helena; ”Sankt Helena” är en onödig försvenskning.'),
 ('Saint Kitts and Nevis',None): ('Saint Kitts och Nevis','Utrikes namnbok anger Saint Kitts och Nevis.'),
 ('Saint Pierre and Miquelon',None): ('Saint Pierre och Miquelon','Skatteverkets svenska landslista anger Saint Pierre och Miquelon.'),
 ('Saint Vincent and the Grenadines',None): ('Saint Vincent och Grenadinerna','Utrikes namnbok anger Saint Vincent och Grenadinerna.'),
 ('Sao Tome and Principe',None): ('São Tomé och Príncipe','Utrikes namnbok anger São Tomé och Príncipe.'),
 ('South Georgia and the South Sandwich Islands',None): ('Sydgeorgien och Sydsandwichöarna','Svensk geografisk namnform; översätt båda geografiska leden och undvik den felaktiga engelska blandformen.'),
 ('Swaziland',None): ('Eswatini','Utrikes namnbok anger det aktuella svenska landsnamnet Eswatini; Swaziland är den tidigare benämningen.'),
 ('Timor-Leste',None): ('Östtimor','Utrikes namnbok anger Östtimor som svenskt landsnamn.'),
 ('United Arab Emirates',None): ('Förenade arabemiraten','Utrikes namnbok anger den svenska formen Förenade arabemiraten med gemen i arabemiraten.'),
}
reviewed=[]
for i in range(161,241):
 e=entries[i-1]
 old=e.msgstr
 key=(e.msgid,e.msgctxt or None)
 if key in changes:
  new,note=changes[key]
  assert old != new, (i,key,old)
  e.msgstr=new
  status='Rättad'
 else:
  new=old
  note='Namnformen kontrollerad mot locations.xml, aktuell PO-kontext och svensk namnreferens/TM; befintlig form behålls.'
  status='Granskad – oförändrad'
 reviewed.append([str(i),e.msgctxt or '',e.msgid,old,new,status,note])
p.save(str(po_path))
audit=base/'review-audit-2026-12-04.tsv'
with audit.open('a',encoding='utf-8',newline='') as f:
 csv.writer(f,delimiter='\t',lineterminator='\n').writerows(reviewed)
review=json.loads((base/'review-changes.json').read_text(encoding='utf-8'))
indices=set(review.get('reviewed_entry_indices',[])) | set(range(161,241))
review['reviewed_entry_indices']=sorted(indices)
review['reviewed_unique_entries']=len(indices)
review['remaining_entries']=len(entries)-len(indices)
review['batch_161_240']={'reviewed_rows':80,'new_translations':0,'corrected_existing':len(changes),'corrected_indices':[i for i in range(161,241) if (entries[i-1].msgid,entries[i-1].msgctxt or None) in changes], 'source':'Swedish Utrikes namnbok, Skatteverket landslista, GNOME source and manually checked Swedish TM'}
review['corrected_existing']=review.get('corrected_existing',0)+len(changes)
for i,row in zip(range(161,241),reviewed):
 if row[5]=='Rättad':
  review['changes'].append({'msgid':row[2],'context':row[1] or None,'old':row[3],'new':row[4],'reason':row[6],'batch':'161-240'})
(base/'review-changes.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'reviewed_rows':len(reviewed),'corrected':len(changes),'reviewed_unique_entries':len(indices),'remaining_entries':len(entries)-len(indices),'reviewed_po_sha256':__import__('hashlib').sha256(po_path.read_bytes()).hexdigest()},ensure_ascii=False))
