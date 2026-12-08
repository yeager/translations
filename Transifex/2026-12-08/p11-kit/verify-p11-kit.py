import json,re,requests
from pathlib import Path
import polib
D=Path(__file__).parent;rows=json.loads((D/'rows.json').read_text());t=next(x.split('=',1)[1] for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'};rid='o:freedesktop:p:p11-kit:r:master';url='https://rest.api.transifex.com/resource_translations';params={'filter[resource]':rid,'filter[language]':'l:sv'};live=[]
while url:
 q=requests.get(url,headers=h,params=params,timeout=60);q.raise_for_status();d=q.json();live+=d['data'];url=d.get('links',{}).get('next');params=None
assert len(live)==305,len(live);by={x['id']:x['attributes']['strings'].get('other','') for x in live};mismatch=[{'id':x['id'],'expected':x['target'],'actual':by.get(x['id'])} for x in rows if by.get(x['id'])!=x['target']];assert not mismatch,mismatch
(D/'live-readback-final.json').write_text(json.dumps(live,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'p11-kit','PO-Revision-Date':'2026-12-08 00:00+0100','Last-Translator':'Swedish l10n reviewers','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for x in rows:po.append(polib.POEntry(msgctxt=x['id'],msgid=x['source'],msgstr=x['target']))
po.save(str(D/'p11-kit-reviewed.sv.po'));(D/'targets-final.txt').write_text('\n'.join(x['target'] for x in rows)+'\n')
rx=re.compile(r'%(?:\d+\$)?[-+#0 ' + "'" + r']*\d*(?:\.\*|\.\d+)?(?:hh|h|ll|l|z|t|j|L)?[diuoxXfFeEgGaAcspn%]')
problems=[]
for x in rows:
 a=sorted(rx.findall(x['source']));b=sorted(rx.findall(x['target']))
 if a!=b:problems.append((x['source'],a,b))
assert not problems,problems
(D/'verification-final.json').write_text(json.dumps({'resource':rid,'expected':305,'readback':len(live),'exact_matches':len(live),'mismatches':0,'changed_translation_texts':sum('target_before' in x for x in rows),'placeholder_mismatches':0},indent=2)+'\n')
print('API readback exact',len(live),'placeholder validation passed; changed',sum('target_before' in x for x in rows))
