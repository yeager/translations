import csv,json,requests,xml.etree.ElementTree as ET
from pathlib import Path
D=Path('translations/Transifex/2026-12-08')
TOKEN=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json'}
with open(D/'backup-work/Transifex/2026-12-08/project-scope.csv',encoding='utf-8',newline='') as f:projects=list(csv.DictReader(f))
with open(D/'backup-work/Transifex/2026-12-08/resource-status-01.csv',encoding='utf-8',newline='') as f:rs=list(csv.DictReader(f))
tree=ET.parse(D/'tm-work/swedish-tm-main/sv-transifex-reviewed.tmx').getroot()
tm={tu.get('tuid'):{v.get('{http://www.w3.org/XML/1998/namespace}lang'):''.join(v.find('seg').itertext()) if v.find('seg') is not None else '' for v in tu.findall('tuv')} for tu in tree.findall('.//tu')}
def get(endpoint,params):
 out=[];url='https://rest.api.transifex.com/'+endpoint
 while url:
  x=requests.get(url,headers=H,params=params,timeout=(8,30));x.raise_for_status();d=x.json();out+=d['data'];url=d.get('links',{}).get('next');params=None
 return out
out={}
for pname in ['tp-lint','l10n-lint','linguaedit']:
 p=next(x for x in projects if x['project'].lower()==pname)
 resources=[x for x in rs if x['project_id']==p['project_id']]
 changes=[];checked=0; reviewed=0
 for resource in resources:
  rid=resource['resource_id'];ss=get('resource_strings',{'filter[resource]':rid});ts=get('resource_translations',{'filter[resource]':rid,'filter[language]':'l:sv'});tmap={x['relationships']['resource_string']['data']['id']:x for x in ts}
  for s in ss:
   t=tmap.get(s['id'])
   if not t: continue
   a=s['attributes'];ta=t['attributes'];source=a.get('strings',{}).get('other') or a.get('key','');target=ta.get('strings',{}).get('other') or ''
   tu=tm.get(t['id']);
   if tu and tu.get('en')==source and tu.get('sv')==target and ta.get('reviewed') is True:checked+=1
   else:changes.append({'id':t['id'],'source':source,'translation':target,'reviewed':ta.get('reviewed'),'tm':tu})
   if ta.get('reviewed') is True: reviewed+=1
 out[pname]={'resource_count':len(resources),'reviewed':reviewed,'tm_verified_and_exact':checked,'needs_review':changes}
 print(pname,'resources',len(resources),'reviewed',reviewed,'exact TM matches',checked,'different/new',len(changes))
 if changes: print(json.dumps(changes[:30],ensure_ascii=False,indent=2))
(D/'existing-tm-comparison.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
