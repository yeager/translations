import json,copy,re,polib
from pathlib import Path
p=Path(__file__).parent
base=p.parent/'homepage-evcc-followup-20270101'
source=json.loads((base/'source-en.json').read_text())
sv=json.loads((base/'sv-common.json').read_text())
changes=[]
for key,after in {'numberOfQueries':'Sökfrågor','numberOfFailQueries':'Misslyckade sökfrågor'}.items():
 before=sv['prowlarr'][key];src=source['prowlarr'][key]
 sv['prowlarr'][key]=after
 changes.append({'key':'prowlarr.'+key,'source':src,'before':before,'after':after})
(p/'sv-common.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'Homepage Swedish review','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','MIME-Version':'1.0','PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review','Language-Team':'Swedish'}
for c in changes:
 assert re.findall(r'{{.*?}}',c['source'])==re.findall(r'{{.*?}}',c['after'])
 po.append(polib.POEntry(msgctxt=c['key'],msgid=c['source'],msgstr=c['after']))
po.save(str(p/'catalog.po'))
(p/'changed.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
def flatten(obj,prefix=()):
 if isinstance(obj,dict):
  for k,v in obj.items():yield from flatten(v,prefix+(k,))
 else:yield prefix,obj
a=dict(flatten(source));b=dict(flatten(sv))
assert a.keys()==b.keys()
for k in a:assert sorted(re.findall(r'{{.*?}}',a[k]))==sorted(re.findall(r'{{.*?}}',b[k])),k
print('Verified',len(a),'keys and interpolation placeholders')
