from pathlib import Path
import json,csv
from urllib.request import urlopen
sha="d4aec8deb0449111537bbe4cd77b961ac7274cfa"
root=Path(__file__).resolve().parent
translations={
'web':{
'lists.change_parent':'Ändra överordnad lista',
'lists.change_parent_description':'Detta ändrar bara var listan visas för dig.',
'lists.done':'Klart',
'lists.move_down':'Flytta ned {{list}}',
'lists.move_up':'Flytta upp {{list}}',
'lists.order.asc':'Namn A–Ö',
'lists.order.count':'Flest bokmärken',
'lists.order.custom':'Anpassad ordning …',
'lists.order.desc':'Namn Ö–A',
'lists.sort':'Sortera listor',
'onboarding.apps_body':'Hämta mobilappen och webbläsartilläggen.',
'onboarding.apps_title':'Spara var du än är',
},
'mobile':{'lists.change_parent':'Ändra överordnad lista'}
}
def leaves(x,p=()):
 if isinstance(x,dict):
  for k,v in x.items():yield from leaves(v,p+(k,))
 else:yield p,x
def put(x,path,value):
 for key in path[:-1]:x=x.setdefault(key,{})
 x[path[-1]]=value
rows=[]
for area,enrel,svrel in [
 ('web','apps/web/lib/i18n/locales/en/translation.json','apps/web/lib/i18n/locales/sv/translation.json'),
 ('mobile','apps/mobile/lib/i18n/locales/en.json','apps/mobile/lib/i18n/locales/sv.json')]:
 with urlopen(f'https://raw.githubusercontent.com/karakeep-app/karakeep/{sha}/{enrel}',timeout=60) as response:fresh=json.load(response)
 old=json.loads((root/'upstream'/enrel).read_text())
 oldflat=dict(leaves(old));newflat=dict(leaves(fresh))
 assert all(newflat.get(k)==v for k,v in oldflat.items())
 added=newflat.keys()-oldflat.keys()
 assert {'.'.join(k) for k in added} <= set(translations[area])
 added={path for path in newflat if '.'.join(path) in translations[area]}
 assert {'.'.join(k) for k in added}==set(translations[area])
 targetpath=root/'proposed'/svrel
 target=json.loads(targetpath.read_text())
 for path in sorted(added):
  key='.'.join(path);text=translations[area][key]
  put(target,path,text)
  rows.append([area,key,newflat[path],text])
 targetpath.write_text(json.dumps(target,ensure_ascii=False,indent=2)+'\n')
 (root/'upstream'/enrel).write_text(json.dumps(fresh,ensure_ascii=False,indent=2)+'\n')
with (root/'refresh-context-20261229.tsv').open('w',newline='') as h:
 w=csv.writer(h,delimiter='\t');w.writerow(['area','key','English','Swedish']);w.writerows(rows)
