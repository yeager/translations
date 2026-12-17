import json
from pathlib import Path
import polib,requests
root=Path(__file__).parent;rows=json.loads((root/'current-rows.json').read_text())
fixes={2964:'Antal skuggningseffekter. Kräver omstart av spelet',2966:'Skuggkartans upplösning. Höga värden kan få spelet att krascha på grafikkort med lite minne!',3025:'Minsta kameravinkel: vid 0° tittar kameran horisontellt längs kartan',3033:'Justera avancerade kamerainställningar',3244:'Återställer till de senast sparade inställningarna',3245:'Osparade ändringar påverkar bara den här sessionen'}
env={ln.split('=',1)[0]:ln.split('=',1)[1].strip().strip('"\'') for ln in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in ln and not ln.startswith('#')};s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com/resource_translations/';changes=[]
for i,t in fixes.items():
 r=rows[i-1];old=r['target'];new={'other':t};g=s.get(base+r['translation_id'],timeout=60);g.raise_for_status();assert g.json()['data']['attributes']['strings']==old,(i,'conflict');changes.append({'row':i,'old':old,'new':new,'translation_id':r['translation_id']})
for x in changes:
 z=s.patch(base+x['translation_id'],json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':x['new'],'reviewed':True}}},timeout=60);z.raise_for_status();g=s.get(base+x['translation_id'],timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];assert a['strings']==x['new'] and a['reviewed'] is True
 i=x['row'];rows[i-1]['target']=x['new'];rows[i-1]['reviewed_flag']=True
 batch=(i-1)//50*50+1;end=batch+49;rp=root/f'line-review-{batch:04d}-{end:04d}.json';d=json.loads(rp.read_text());q=next(y for y in d['rows'] if y['row']==i);q['before_forms']=x['old'];q['after_forms']=x['new'];q['decision']='change';q['rationale']='Återställer avslutande skiljetecken enligt källtexten.';d['changes_proposed']=sum(y['decision']=='change' for y in d['rows']);rp.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
 po=polib.pofile(str(root/f'batch-{batch}-{end:04d}.sv.po'));next(e for e in po if e.msgctxt==rows[i-1]['resource_string_id']).msgstr=x['new']['other'];po.save(str(root/f'batch-{batch}-{end:04d}.sv.po'));(root/f'batch-{batch}-targets.txt').write_text('\n'.join(e.msgstr for e in po)+'\n')
 vp=root/f'batch-{batch}-{end:04d}-live-verification.json';v=json.loads(vp.read_text());next(y for y in v['rows'] if y['row']==i)['live_forms']=x['new'];vp.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
p=root/'current-rows.json';p.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');print('Corrected and read back',len(changes),'strings')
