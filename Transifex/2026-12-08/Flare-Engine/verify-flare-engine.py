import json,re,requests
from pathlib import Path
import polib
base=Path(__file__).parent;t=next(x.split('=',1)[1] for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'};summary={}
rx=re.compile(r'%(?:\d+\$)?[-+#0 ' + "'" + r']*\d*(?:\.\*|\.\d+)?(?:hh|h|ll|l|z|t|j|L)?[diuoxXfFeEgGaAcspn%]')
for slug,rid,count in [('data-pot','o:flareorg:p:flare-engine:r:data-pot',20),('engine-pot','o:flareorg:p:flare-engine:r:engine-pot',531)]:
 D=base/slug;rows=json.loads((D/'rows.json').read_text());url='https://rest.api.transifex.com/resource_translations';params={'filter[resource]':rid,'filter[language]':'l:sv'};live=[]
 while url:
  q=requests.get(url,headers=h,params=params,timeout=60);q.raise_for_status();d=q.json();live+=d['data'];url=d.get('links',{}).get('next');params=None
 assert len(live)==count,(slug,len(live));by={x['id']:x['attributes']['strings'].get('other','') for x in live};mismatch=[(x['id'],x['target'],by.get(x['id'])) for x in rows if by.get(x['id'])!=x['target']];assert not mismatch,mismatch
 (D/'live-readback-final.json').write_text(json.dumps(live,ensure_ascii=False,indent=2)+'\n')
 po=polib.POFile();po.metadata={'Project-Id-Version':'Flare Engine','PO-Revision-Date':'2026-12-08 00:00+0100','Last-Translator':'Swedish l10n reviewers','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
 bad=[]
 for x in rows:
  po.append(polib.POEntry(msgctxt=x['id'],msgid=x['source'],msgstr=x['target']))
  if sorted(rx.findall(x['source']))!=sorted(rx.findall(x['target'])):bad.append(x['source'])
 assert not bad,(slug,bad)
 po.save(str(D/f'flare-{slug}-reviewed.sv.po'));(D/'targets-final.txt').write_text('\n'.join(x['target'] for x in rows)+'\n');nchanged=sum('target_before' in x for x in rows);summary[slug]={'strings':count,'exact_readback':len(live),'mismatches':0,'changed':nchanged,'placeholder_mismatches':0}
 (D/'verification-final.json').write_text(json.dumps(summary[slug],ensure_ascii=False,indent=2)+'\n')
 print(slug,'API exact',len(live),'changed',nchanged)
(base/'verification-final.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
