import json,requests
from pathlib import Path
import polib
base=Path(__file__).parent
rows=json.loads((base/'rows.json').read_text())
fix={57:'Omgivningsljus',65:'LCD med CCFL-bakbelysning',67:'LCD med stort färgomfång och CCFL-bakbelysning',68:'LCD med stort färgomfång och RGB-LED-bakbelysning',136:'Inga kända upphovsrättsbegränsningar gäller för den här profilen'}
for i,t in fix.items(): rows[i-1]['target']=t
(base/'rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
tok=next(x.split('=',1)[1] for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+tok,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'}; RH={'Authorization':'Bearer '+tok,'Accept':'application/vnd.api+json'}
changes=[{'type':'resource_translations','id':rows[i-1]['id'],'attributes':{'strings':{'other':rows[i-1]['target']}}} for i in fix]
r=requests.patch('https://rest.api.transifex.com/resource_translations',headers=H,json={'data':changes},timeout=90);r.raise_for_status();print('PATCH',len(changes),r.status_code)
# Read the entire live resource back, following pagination.
url='https://rest.api.transifex.com/resource_translations'; params={'filter[resource]':'o:freedesktop:p:colord:r:main','filter[language]':'l:sv'}; live=[]
while url:
 q=requests.get(url,headers=RH,params=params,timeout=60);q.raise_for_status();d=q.json();live.extend(d['data']);url=d.get('links',{}).get('next');params=None
assert len(live)==251, len(live)
by={x['id']:x['attributes']['strings'].get('other','') for x in live}
mismatch=[(x['id'],x['target'],by.get(x['id'])) for x in rows if by.get(x['id'])!=x['target']]
assert not mismatch,mismatch
(base/'live-readback-final.json').write_text(json.dumps(live,ensure_ascii=False,indent=2)+'\n')
(base/'verification-final.json').write_text(json.dumps({'resource':'o:freedesktop:p:colord:r:main','expected':251,'readback':len(live),'exact_matches':len(live),'mismatches':0,'updated_rows':[rows[i-1]['id'] for i in fix]},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'colord','PO-Revision-Date':'2026-12-08 00:00+0100','Last-Translator':'Swedish l10n reviewers','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for x in rows:
 e=polib.POEntry(msgctxt=x.get('key') or x['id'],msgid=x['source'],msgstr=x['target']);po.append(e)
po.save(str(base/'colord-reviewed-final.po'))
(base/'targets-final.txt').write_text('\n'.join(x['target'] for x in rows)+'\n')
print('VERIFIED',len(live),'rows exact; PO regenerated')
