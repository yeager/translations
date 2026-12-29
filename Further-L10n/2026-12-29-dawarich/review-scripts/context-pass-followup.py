from pathlib import Path
import yaml,csv,json
root=Path(__file__).resolve().parents[1]
changes={
'main-draft/sv.yml':[
('skrivskyddad API-token från GeoPulse','API-token med enbart läsbehörighet från GeoPulse'),
('skrivskyddad API-nyckel i TREK','API-nyckel med enbart läsbehörighet i TREK')],
'proposed/config/locales/achievements.sv.yml':[
('Ett besökt land räknas till denna samling även om dess regioner är ofullständiga.','Ett besökt land räknas till samlingen även om du inte har utforskat alla dess regioner.'),
('breadcrumb: Brödsmula','breadcrumb: Navigeringssökväg'),
('import_data: Importdata','import_data: Importera data'),
('Detektionen av regioner baseras på ungefärliga gränser.',"'Regioner identifieras utifrån ungefärliga gränser. Källor:'"),
('locked: Låst.','locked: Låst')]
}
for name,pairs in changes.items():
 p=root/name;s=p.read_text()
 for old,new in pairs:
  assert old in s or new in s,(name,old)
  s=s.replace(old,new)
 yaml.safe_load(s)
 p.write_text(s)
# Keep the review table aligned with the actual main catalog.
def flat(x,p=()):
 if isinstance(x,dict):
  for k,v in x.items():yield from flat(v,p+(str(k),))
 elif isinstance(x,list):
  for i,v in enumerate(x):yield from flat(v,p+(str(i),))
 elif isinstance(x,str):yield '.'.join(p),x
values=dict(flat(yaml.safe_load((root/'main-draft/sv.yml').read_text())['sv']))
table=root/'qa/main-draft-review.tsv'
with table.open(newline='') as f:
 reader=csv.DictReader(f,delimiter='\t');fields=reader.fieldnames;rows=list(reader)
for row in rows:
 if row['Swedish draft']!=values[row['key']]:
  row['Swedish draft']=values[row['key']]
  row['origin']='Contextual correction'
  row['review']='context reviewed'
with table.open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)
