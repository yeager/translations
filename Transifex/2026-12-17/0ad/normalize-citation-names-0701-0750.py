import json
from pathlib import Path
import requests,polib
root=Path(__file__).parent
p=root/'current-rows.json';rows=json.loads(p.read_text())
files={}
for a,b in [(651,700),(701,750)]:
 f=root/f'line-review-{a:04d}-{b:04d}.json';files[(a,b)]=(f,json.loads(f.read_text()))
fixes={}
for i in range(651,751):
 old=rows[i-1]['target'].get('other','');new=old.replace('Plutarchus','Plutarchos').replace('Diogenes Laertius','Diogenes Laertios').replace('”Filosofernas liv och läror”','”Om kända filosofers liv och tankar”').replace('”Sayings of Romans”','”Romerska tänkespråk”')
 if i==722:new=new.replace('Filosofin har lärt mig att frivilligt göra det som andra bara gör av rädsla för lagen.','Filosofin har lärt mig detta: att frivilligt göra det som andra bara gör av rädsla för lagen.')
 if new!=old: fixes[i]=(old,new)
E={line.split('=',1)[0]:line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in line and not line.startswith('#')}
s=requests.Session();s.headers.update({'Authorization':'Bearer '+E['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
results=[]
for i,(before,after) in fixes.items():
 x=rows[i-1];url='https://rest.api.transifex.com/resource_translations/'+x['translation_id'];g=s.get(url,timeout=60);g.raise_for_status();attrs=g.json()['data']['attributes'];live=(attrs.get('strings') or {}).get('other','')
 if live==before:
  resp=s.patch(url,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':{'other':after},'reviewed':True}}},timeout=60);resp.raise_for_status()
 elif live==after and attrs.get('reviewed') is True:pass
 else:raise RuntimeError(f'Unexpected preflight row {i}: {live!r}')
 g=s.get(url,timeout=60);g.raise_for_status();attrs=g.json()['data']['attributes'];got=(attrs.get('strings') or {}).get('other','')
 if got!=after or attrs.get('reviewed') is not True:raise RuntimeError(f'Readback failed row {i}')
 rows[i-1]['target']={'other':got};rows[i-1]['reviewed_flag']=True
 results.append({'row':i,'translation_id':x['translation_id'],'before':before,'after':after,'readback':got,'verified':True,'reviewed_status_readback_verified':True})
 for (a,b),(f,d) in files.items():
  if a<=i<=b:
   item=next(y for y in d['rows'] if y['row']==i);item['after']=after;item['rationale'] += ' Standardized historical personal/work references against the Swedish NE form.'
   break
p.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
for (a,b),(f,d) in files.items():f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
for a,b in [(651,700),(701,750)]:
 f=root/f'line-review-{a:04d}-{b:04d}.json'; d=json.loads(f.read_text()); po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
 for q in d['rows']:
  e=polib.POEntry(msgctxt=q['resource_string_id'],msgid=q['source'],msgstr=q['after']);
  if '%(' in q['source']:e.flags.append('python-format')
  po.append(e)
 po.save(str(root/f'batch-{a:04d}-{b:04d}.sv.po'))
 (root/f'batch-{a:04d}-targets.txt').write_text('\n'.join(q['after'] for q in d['rows'] if q['decision']=='change')+'\n')
# update readback ledgers
for a,b in [(651,700),(701,750)]:
 f=root/f'line-review-{a:04d}-{b:04d}-readback.json';d=json.loads(f.read_text());existing={x['row']:x for x in d.get('changes',[])}
 for z in results:
  if a<=z['row']<=b:
   existing[z['row']].update(z);existing[z['row']]['patch_sent_this_script']=True
 d['changes']=list(existing.values());d['verified']=len(existing);d['reviewed_status_verified']=len(existing);d['rows_read_back']=len(existing);d['followup_api_patches']=sum(1 for z in results if a<=z['row']<=b)
 f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'followup_corrections':len(fixes),'rows':results},ensure_ascii=False))
