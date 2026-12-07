import json,re,requests,polib
from pathlib import Path
from datetime import datetime,timezone
b=Path(__file__).parent;rows=json.loads((b/'nextcloud-doc-eb44-before.json').read_text())
fix={0:'Appar med meddelandeintegration',1:'Flera appar integreras med meddelanden i Talk. De gör att du kan omvandla meddelanden till uppgifter eller dela innehåll direkt i konversationer.',5:'Snabbmenyn för ett Talk-meddelande med alternativet att skapa ett Deck-kort',6:'Dialogrutan för att skapa ett Deck-kort öppnad från ett Talk-meddelande',9:'Deck-kortets meny med alternativet att dela i en Talk-chatt',10:'Talk-chatt som visar ett delat Deck-kort'}
for i,t in fix.items():rows[i]['target']=t
T=next(x.split('=',1)[1] for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();h={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json'};bulk={**h,'Content-Type':'application/vnd.api+json;profile="bulk"'};before=json.loads((b/'nextcloud-doc-eb44-before.json').read_text())
for x,y in zip(rows,before):
 q=s.get('https://rest.api.transifex.com/resource_translations/'+x['id'],headers=h,timeout=45);q.raise_for_status();cur=((q.json()['data']['attributes'].get('strings')or{}).get('other')or'');assert cur==(y['target']or''),x['id']
 for pat in (r'%(?:\d+\$)?[sdif]',r'\{[^{}]+\}'):
  assert sorted(re.findall(pat,x['source']))==sorted(re.findall(pat,x['target'])),x['id']
 assert x['source'].count('`')==x['target'].count('`'),x['id']
changes=[x for x,y in zip(rows,before) if x['target']!=(y['target']or'')]
q=s.patch('https://rest.api.transifex.com/resource_translations',headers=bulk,json={'data':[{'type':'resource_translations','id':x['id'],'attributes':{'strings':{'other':x['target']}}} for x in changes]},timeout=90);q.raise_for_status();after=[]
for x in rows:
 q=s.get('https://rest.api.transifex.com/resource_translations/'+x['id'],headers=h,timeout=45);q.raise_for_status();v=((q.json()['data']['attributes'].get('strings')or{}).get('other')or'');assert v==x['target'],x['id'];after.append({**x,'readback':v})
(b/'nextcloud-doc-eb44-reviewed-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(b/'nextcloud-doc-eb44-after.json').write_text(json.dumps(after,ensure_ascii=False,indent=2)+'\n')
rec={'project':'Nextcloud user documentation','resource':rows[0]['resource'],'language':'sv','date':'2026-12-07','reviewed_at':datetime.now(timezone.utc).isoformat(),'rows':[{**x,'pluralized':False,'reviewed_this_pass':True} for x in rows],'readback_verified':True,'reviewed_strings':len(rows),'changed_strings':len(changes),'reviewed_flag_set':False,'reviewed_flag_note':'Transifex role does not allow reviewed flag (403, previously verified).'};(b/'nextcloud-doc-eb44-review-receipt.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n')
p=polib.POFile();p.metadata={'Project-Id-Version':'Nextcloud User Documentation','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);','MIME-Version':'1.0','Last-Translator':'Swedish review','Language-Team':'Swedish','PO-Revision-Date':datetime.now().strftime('%Y-%m-%d %H:%M%z')}
for x in rows:p.append(polib.POEntry(msgid=x['source'],msgstr=x['target'],msgctxt=x['key']))
p.save(str(b/'nextcloud-doc-eb44.sv.po'));(b/'nextcloud-doc-eb44-targets.txt').write_text('\n'.join(x['target'] for x in rows)+'\n');print('changed',len(changes),'reviewed',len(rows),'readback',len(after))
