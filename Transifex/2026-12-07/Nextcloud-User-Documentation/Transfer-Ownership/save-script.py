import json,re,requests,polib
from pathlib import Path
from datetime import datetime,timezone
b=Path(__file__).parent;rows=json.loads((b/'nextcloud-transfer-ownership-before.json').read_text())
targets={0:'Överför ägarskap',1:'Användare kan överföra ägarskapet för filer och mappar till andra användare. Delningsinställningar och behörigheter för de överförda filerna och mapparna följer också med till den nya ägaren.',2:'Gå till *Inställningar* > *Delning*.',10:'Avisering om godkännande av filöverföring'}
for i,t in targets.items():rows[i]['target']=t
T=next(x.split('=',1)[1] for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();h={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json'};bulk={**h,'Content-Type':'application/vnd.api+json;profile="bulk"'};before=json.loads((b/'nextcloud-transfer-ownership-before.json').read_text())
for x,y in zip(rows,before):
 q=s.get('https://rest.api.transifex.com/resource_translations/'+x['id'],headers=h,timeout=45);q.raise_for_status();cur=((q.json()['data']['attributes'].get('strings')or{}).get('other')or'');assert cur==(y['target']or''),x['id']
for x in rows:
 for pattern in (r'%(?:\d+\$)?[sdif]',r'\{[^{}]+\}',r'https?://[^ >]+'):
  assert sorted(re.findall(pattern,x['source']))==sorted(re.findall(pattern,x['target'])),(x['id'],pattern)
 assert x['source'].count('*')==x['target'].count('*'),x['id']
 assert x['source'].count('`')==x['target'].count('`'),x['id']
changes=[rows[i] for i in targets]
q=s.patch('https://rest.api.transifex.com/resource_translations',headers=bulk,json={'data':[{'type':'resource_translations','id':x['id'],'attributes':{'strings':{'other':x['target']}}} for x in changes]},timeout=90);q.raise_for_status();after=[]
for x in rows:
 q=s.get('https://rest.api.transifex.com/resource_translations/'+x['id'],headers=h,timeout=45);q.raise_for_status();v=((q.json()['data']['attributes'].get('strings')or{}).get('other')or'');assert v==x['target'],x['id'];after.append({**x,'readback':v})
(b/'nextcloud-transfer-ownership-reviewed-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(b/'nextcloud-transfer-ownership-after.json').write_text(json.dumps(after,ensure_ascii=False,indent=2)+'\n')
rec={'project':'Nextcloud user documentation','resource':rows[0]['resource'],'language':'sv','date':'2026-12-07','reviewed_at':datetime.now(timezone.utc).isoformat(),'rows':[{**x,'pluralized':False,'reviewed_this_pass':True} for x in rows],'readback_verified':True,'reviewed_strings':len(rows),'changed_strings':len(changes),'reviewed_flag_set':False,'reviewed_flag_note':'Transifex role does not allow reviewed flag (403, previously verified).'};(b/'nextcloud-transfer-ownership-review-receipt.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n')
p=polib.POFile();p.metadata={'Project-Id-Version':'Nextcloud User Documentation','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);','MIME-Version':'1.0','Last-Translator':'Swedish review','Language-Team':'Swedish','PO-Revision-Date':datetime.now().strftime('%Y-%m-%d %H:%M%z')}
for x in rows:p.append(polib.POEntry(msgid=x['source'],msgstr=x['target'],msgctxt=x['key']))
p.save(str(b/'nextcloud-transfer-ownership.sv.po'));(b/'nextcloud-transfer-ownership-targets.txt').write_text('\n'.join(x['target'] for x in rows)+'\n');print('changed',len(changes),'reviewed',len(rows),'readback',len(after))
