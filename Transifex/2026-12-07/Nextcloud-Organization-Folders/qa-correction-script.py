import json,requests,polib
from pathlib import Path
b=Path(__file__).parent
p=b/'nextcloud-orgfolders-reviewed-rows.json';rows=json.loads(p.read_text())
fix={214:'Ansvariga har åtkomst till inställningarna för resurser på toppnivå där arv av behörighet för ansvariga är aktiverat. Administratörer har åtkomst till inställningarna för alla resurser, oavsett arvsinställning.',44:'Användaren ansvarar inte för resursen ',45:'Gruppen ansvarar inte för resursen',46:'Organisationsrollen ansvarar inte för resursen',47:'Organisationen ansvarar inte för resursen',159:'Dessa behörigheter gäller alla medlemmar som läggs till i nästa avsnitt med behörighetsnivån ansvarig, samt alla ansvariga som ärvs från nivån ovanför',160:'Dessa behörigheter gäller alla medlemmar som läggs till i nästa avsnitt med behörighetsnivån ansvarig',163:'Dessa behörigheter gäller alla medlemmar som läggs till i nästa avsnitt med behörighetsnivån medlem'}
T=next(x.split('=',1)[1] for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();h={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json'};bulk={**h,'Content-Type':'application/vnd.api+json;profile="bulk"'}
changes=[]
for i,t in fix.items():
 x=rows[i]
 q=s.get('https://rest.api.transifex.com/resource_translations/'+x['id'],headers=h,timeout=40);q.raise_for_status();cur=((q.json()['data']['attributes'].get('strings') or {}).get('other') or '')
 assert cur==x['target'],(i,cur,x['target'])
 x['target']=t;changes.append(x)
q=s.patch('https://rest.api.transifex.com/resource_translations',headers=bulk,json={'data':[{'type':'resource_translations','id':x['id'],'attributes':{'strings':{'other':x['target']}}} for x in changes]},timeout=90);q.raise_for_status()
after=[]
for x in rows:
 q=s.get('https://rest.api.transifex.com/resource_translations/'+x['id'],headers=h,timeout=45);q.raise_for_status();v=((q.json()['data']['attributes'].get('strings') or {}).get('other') or '');assert v==x['target'],x['id'];after.append({**x,'readback':v})
for name,data in [('nextcloud-orgfolders-reviewed-rows.json',rows),('nextcloud-orgfolders-after.json',after)]: (b/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
before=json.loads((b/'nextcloud-orgfolders-before.json').read_text())
rec=json.loads((b/'nextcloud-orgfolders-review-receipt.json').read_text()); rec['reviewed_at']=__import__('datetime').datetime.now(__import__('datetime').timezone.utc).isoformat();rec['rows']=[{**x,'pluralized':False,'reviewed_this_pass':True} for x in rows];rec['changed_strings']=sum(x['target']!=(y.get('target') or '') for x,y in zip(rows,before))
(b/'nextcloud-orgfolders-review-receipt.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'Nextcloud Organization Folders','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);','MIME-Version':'1.0','Last-Translator':'Swedish review','Language-Team':'Swedish','PO-Revision-Date':__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M%z')}
for x in rows:po.append(polib.POEntry(msgid=x['source'],msgstr=x['target'],msgctxt=x['key']))
po.save(str(b/'nextcloud-orgfolders.sv.po'))
(b/'nextcloud-orgfolders-targets.txt').write_text('\n'.join(x['target'] for x in rows)+'\n')
print('corrected',len(changes),'reviewed',len(rows),'readback',len(after),'total changed',rec['changed_strings'])
