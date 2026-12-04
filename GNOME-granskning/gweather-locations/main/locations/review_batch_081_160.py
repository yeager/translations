import csv, json
from pathlib import Path
import polib
base=Path(__file__).parent
po_path=base/'gweather-locations.main.sv.reviewed.po'
p=polib.pofile(str(po_path), wrapwidth=0)
entries=[e for e in p if not e.obsolete and (e.msgid or e.msgid_plural)]
assert len(entries)==4927
changes={
 ('French Southern Territories',None): ('Franska södra territorierna','Detta är ISO-territoriet TF. Svensk landskodlista använder Franska Södra territorierna; normaliserad svensk löptext med gemen efter första ordet.'),
 ('Hong Kong',None): ('Hongkong','Svensk landskodlista skriver Hongkong.'),
 ('Kazakhstan',None): ('Kazakstan','Svensk landskodlista använder Kazakstan.'),
 ('Macau','Country'): ('Macao','Källkontexten anger landet/territoriet Macao; svensk landskodlista använder Macao. Stadsposten har separat kontext.'),
 ('Macedonia',None): ('Nordmakedonien','ISO MK avser numera Nordmakedonien; svensk landskodlista använder det uppdaterade namnet.'),
 ('Mozambique',None): ('Moçambique','Svensk landskodlista använder Moçambique.'),
}
reviewed=[]
for i in range(81,161):
 e=entries[i-1]
 old=e.msgstr
 key=(e.msgid,e.msgctxt)
 if key in changes:
  new,note=changes[key]
  assert old != new, (i,key,old)
  e.msgstr=new
  status='Rättad'
 else:
  new=old
  note='Lands-/regionsnamnet kontrollerat mot svensk landskodlista och Locations.xml; behålls.'
  status='Granskad – oförändrad'
 reviewed.append([str(i),e.msgctxt or '',e.msgid,old,new,status,note])
p.save(str(po_path))
# Append batch audit, retaining existing rows.
audit=base/'review-audit-2026-12-04.tsv'
with audit.open('a',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 w.writerows(reviewed)
review=json.loads((base/'review-changes.json').read_text(encoding='utf-8'))
indices=set(review.get('reviewed_entry_indices',[])) | set(range(81,161))
review['reviewed_entry_indices']=sorted(indices)
review['reviewed_unique_entries']=len(indices)
review['remaining_entries']=len(entries)-len(indices)
review['batch_081_160']={'reviewed_rows':80,'new_translations':0,'corrected_existing':len(changes),'corrected_indices':[i for i in range(81,161) if (entries[i-1].msgid,entries[i-1].msgctxt) in changes], 'source': 'Skatteverket, Landskoder (ISO 3166-1 alpha 2), and upstream Locations.xml'}
review['new_translations']=review.get('new_translations',0)
review['corrected_existing']=review.get('corrected_existing',0)+len(changes)
review['changes'].extend({'msgid':en,'context':ctx,'old':entries[i-1].msgstr if False else old,'new':new,'reason':reason,'batch':'081-160'} for (en,ctx),(new,reason) in changes.items() for i,old in [(next(i for i in range(81,161) if entries[i-1].msgid==en and entries[i-1].msgctxt==ctx), '')])
# Repair old values in change records from batch audit records.
for row in reviewed:
 if row[5]=='Rättad':
  item=next(x for x in review['changes'] if x.get('msgid')==row[2] and x.get('context')== (row[1] or None) and x.get('batch')=='081-160')
  item['old']=row[3]
(base/'review-changes.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
