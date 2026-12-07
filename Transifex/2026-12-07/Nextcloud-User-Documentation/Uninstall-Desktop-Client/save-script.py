import json,re,requests,polib
from pathlib import Path
from datetime import datetime,timezone
b=Path(__file__).parent;rows=json.loads((b/'nextcloud-doc-cc1-before.json').read_text())
fix={3:'För respektive operativsystem:',6:'Tänk också på att avinstallation av skrivbordsklienten inte tar bort :ref:`användarens konfigurationsfil <desktop-configuration-file>` eller synkroniserade data.',7:'Överväg att använda serverfunktionen `fjärradering <https://nextcloud.com/de/blog/nextcloud-desktop-client-2-6-1-brings-remote-wipe-dark-mode-support-to-mac-os-x-and-more/>`_ för att ta bort data (synkroniseringsmappar). Funktionen finns i alla klienter.',13:' :ref:`Användarens konfigurationsfil <desktop-configuration-file>` finns i ``%APPDATA%\\Nextcloud\\nextcloud.cfg``.',18:'Från och med version 33.0.0 finns :ref:`användarens konfigurationsfil <desktop-configuration-file>` i ``$HOME/Library/Containers/com.nextcloud.desktopclient/Data/Library/Preferences/Nextcloud/nextcloud.cfg``. I äldre versioner finns den i ``$HOME/Library/Preferences/Nextcloud/nextcloud.cfg``.',23:'Konfigurationsfilen :ref:`för användaren <desktop-configuration-file>` finns i *$HOME/.config/Nextcloud/nextcloud.cfg*.'}
for i,t in fix.items():rows[i]['target']=t
T=next(x.split('=',1)[1] for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();h={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json'};bulk={**h,'Content-Type':'application/vnd.api+json;profile="bulk"'};before=json.loads((b/'nextcloud-doc-cc1-before.json').read_text())
for x,y in zip(rows,before):
 q=s.get('https://rest.api.transifex.com/resource_translations/'+x['id'],headers=h,timeout=45);q.raise_for_status();cur=((q.json()['data']['attributes'].get('strings')or{}).get('other')or'');assert cur==(y['target']or''),x['id']
 for pat in (r'%(?:\d+\$)?[sdif]',r'\{[^{}]+\}',r'https?://[^ >]+',r'``[^`]+``'):
  assert sorted(re.findall(pat,x['source']))==sorted(re.findall(pat,x['target'])),(x['id'],pat)
 assert x['source'].count('*')==x['target'].count('*'),x['id']
 assert x['source'].count('`')==x['target'].count('`'),x['id']
 assert x['source'].count(':ref:')==x['target'].count(':ref:'),x['id']
changes=[x for x,y in zip(rows,before) if x['target']!=(y['target']or'')]
q=s.patch('https://rest.api.transifex.com/resource_translations',headers=bulk,json={'data':[{'type':'resource_translations','id':x['id'],'attributes':{'strings':{'other':x['target']}}} for x in changes]},timeout=90);q.raise_for_status();after=[]
for x in rows:
 q=s.get('https://rest.api.transifex.com/resource_translations/'+x['id'],headers=h,timeout=45);q.raise_for_status();v=((q.json()['data']['attributes'].get('strings')or{}).get('other')or'');assert v==x['target'],x['id'];after.append({**x,'readback':v})
(b/'nextcloud-doc-cc1-reviewed-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(b/'nextcloud-doc-cc1-after.json').write_text(json.dumps(after,ensure_ascii=False,indent=2)+'\n')
rec={'project':'Nextcloud user documentation','resource':rows[0]['resource'],'language':'sv','date':'2026-12-07','reviewed_at':datetime.now(timezone.utc).isoformat(),'rows':[{**x,'pluralized':False,'reviewed_this_pass':True} for x in rows],'readback_verified':True,'reviewed_strings':len(rows),'changed_strings':len(changes),'reviewed_flag_set':False,'reviewed_flag_note':'Transifex role does not allow reviewed flag (403, previously verified).'};(b/'nextcloud-doc-cc1-review-receipt.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n')
p=polib.POFile();p.metadata={'Project-Id-Version':'Nextcloud User Documentation','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);','MIME-Version':'1.0','Last-Translator':'Swedish review','Language-Team':'Swedish','PO-Revision-Date':datetime.now().strftime('%Y-%m-%d %H:%M%z')}
for x in rows:p.append(polib.POEntry(msgid=x['source'],msgstr=x['target'],msgctxt=x['key']))
p.save(str(b/'nextcloud-doc-cc1.sv.po'));(b/'nextcloud-doc-cc1-targets.txt').write_text('\n'.join(x['target'] for x in rows)+'\n');print('changed',len(changes),'reviewed',len(rows),'readback',len(after))
