import json,requests,polib
from pathlib import Path
from datetime import datetime,timezone
b=Path(__file__).parent;rows=json.loads((b/'owncloud-mermaid-before.json').read_text());fix={0:'Filen är stor, så direktförhandsvisningen har pausats för att redigeraren ska fortsätta fungera smidigt.',1:'Visa förhandsvisningen ändå',2:'Källkod för Mermaid-diagram',3:'Diagrammet kunde inte återges. Kontrollera syntaxen.',5:'Mermaid-diagram',6:'Mermaid-redigerare'}
for i,t in fix.items():rows[i]['target']=t
T=next(x.split('=',1)[1] for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();h={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json'};bulk={**h,'Content-Type':'application/vnd.api+json;profile="bulk"'};before=json.loads((b/'owncloud-mermaid-before.json').read_text())
for x,y in zip(rows,before):
 q=s.get('https://rest.api.transifex.com/resource_translations/'+x['id'],headers=h,timeout=45);q.raise_for_status();cur=((q.json()['data']['attributes'].get('strings')or{}).get('other')or'');assert cur==(y['target']or''),x['id']
changes=[x for x,y in zip(rows,before) if x['target']!=(y['target']or'')]
q=s.patch('https://rest.api.transifex.com/resource_translations',headers=bulk,json={'data':[{'type':'resource_translations','id':x['id'],'attributes':{'strings':{'other':x['target']}}} for x in changes]},timeout=90);q.raise_for_status();after=[]
for x in rows:
 q=s.get('https://rest.api.transifex.com/resource_translations/'+x['id'],headers=h,timeout=45);q.raise_for_status();v=((q.json()['data']['attributes'].get('strings')or{}).get('other')or'');assert v==x['target'],x['id'];after.append({**x,'readback':v})
(b/'owncloud-mermaid-reviewed-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(b/'owncloud-mermaid-after.json').write_text(json.dumps(after,ensure_ascii=False,indent=2)+'\n')
rec={'project':'ownCloud Infinite Scale','resource':rows[0]['resource'],'language':'sv','date':'2026-12-07','reviewed_at':datetime.now(timezone.utc).isoformat(),'rows':[{**x,'pluralized':False,'reviewed_this_pass':True} for x in rows],'readback_verified':True,'reviewed_strings':len(rows),'changed_strings':len(changes),'reviewed_flag_set':False,'reviewed_flag_note':'Transifex role does not allow reviewed flag (403, previously verified).'};(b/'owncloud-mermaid-review-receipt.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n')
p=polib.POFile();p.metadata={'Project-Id-Version':'ownCloud Web: Mermaid Editor','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);','MIME-Version':'1.0','Last-Translator':'Swedish review','Language-Team':'Swedish','PO-Revision-Date':datetime.now().strftime('%Y-%m-%d %H:%M%z')}
for x in rows:p.append(polib.POEntry(msgid=x['source'],msgstr=x['target'],msgctxt=x['id'].split(':l:',1)[0]))
p.save(str(b/'owncloud-mermaid.sv.po'));(b/'owncloud-mermaid-targets.txt').write_text('\n'.join(x['target'] for x in rows)+'\n');print('changed',len(changes),'reviewed',len(rows),'readback',len(after))
