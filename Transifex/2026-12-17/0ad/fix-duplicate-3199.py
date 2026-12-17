import json
from pathlib import Path
import polib,requests
root=Path(__file__).parent;rows=json.loads((root/'current-rows.json').read_text());i=3199;r=rows[i-1];old=r['target'];new={'other':'Antal enheter som utbildas i varje grupp som standard.'}
env={ln.split('=',1)[0]:ln.split('=',1)[1].strip().strip('"\'') for ln in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in ln and not ln.startswith('#')};s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});url='https://rest.api.transifex.com/resource_translations/'+r['translation_id'];g=s.get(url,timeout=60);g.raise_for_status();assert g.json()['data']['attributes']['strings']==old
x=s.patch(url,json={'data':{'type':'resource_translations','id':r['translation_id'],'attributes':{'strings':new,'reviewed':True}}},timeout=60);x.raise_for_status();g=s.get(url,timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];assert a['strings']==new and a['reviewed'] is True
r['target']=new;r['reviewed_flag']=True;(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
d=json.loads((root/'line-review-3151-3200.json').read_text());z=next(x for x in d['rows'] if x['row']==i);z['before_forms']=old;z['after_forms']=new;z['decision']='change';z['rationale']='Tar bort oavsiktlig dubbel upprepning; naturlig ordföljd.';d['changes_proposed']=sum(x['decision']=='change' for x in d['rows']);(root/'line-review-3151-3200.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
po=polib.pofile(str(root/'batch-3151-3200.sv.po'));next(e for e in po if e.msgctxt==r['resource_string_id']).msgstr=new['other'];po.save(str(root/'batch-3151-3200.sv.po'));(root/'batch-3151-targets.txt').write_text('\n'.join(e.msgstr for e in po)+'\n')
v=json.loads((root/'batch-3151-3200-live-verification.json').read_text());next(x for x in v['rows'] if x['row']==i)['live_forms']=new;(root/'batch-3151-3200-live-verification.json').write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
print('row 3199 patched and read back')
