import json
from pathlib import Path
import polib,requests
root=Path(__file__).parent
p=root/'current-rows.json';rows=json.loads(p.read_text())
fixes={2920:'Välj renderingssystem. Vulkan rekommenderas om det stöds. Kräver omstart av spelet',2922:'Standardrenderingssystem med OpenGL och GLSL. Kräver omstart av spelet',2924:'Modernt API som kräver aktuella drivrutiner. Kräver omstart av spelet',2933:'Långsam men högkvalitativ kantutjämning med två prov per bildpunkt. Stöds med GL3.3+.',2935:'Långsam men högkvalitativ kantutjämning med fyra prov per bildpunkt. Stöds med GL3.3+.',2937:'Långsam men högkvalitativ kantutjämning med åtta prov per bildpunkt. Stöds med GL3.3+.',2939:'Långsam men högkvalitativ kantutjämning med sexton prov per bildpunkt. Stöds med GL3.3+.'}
env={ln.split('=',1)[0]:ln.split('=',1)[1].strip().strip('"\'') for ln in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in ln and not ln.startswith('#')};s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com/resource_translations/'
changes=[]
for i,t in fixes.items():
 r=rows[i-1];old=r['target'];new={'other':t};g=s.get(base+r['translation_id'],timeout=60);g.raise_for_status();assert (g.json()['data']['attributes'].get('strings') or {})==old,(i,'conflict')
 x={'row':i,'translation_id':r['translation_id'],'old':old,'new':new};changes.append(x)
for x in changes:
 z=s.patch(base+x['translation_id'],json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':x['new'],'reviewed':True}}},timeout=60);z.raise_for_status()
 g=s.get(base+x['translation_id'],timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];assert a.get('strings')==x['new'] and a.get('reviewed') is True
 i=x['row'];rows[i-1]['target']=x['new'];rows[i-1]['reviewed_flag']=True
p.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
rp=root/'line-review-2901-2950.json';d=json.loads(rp.read_text())
for x in changes:
 i=x['row'];v=next(y for y in d['rows'] if y['row']==i);v['before_forms']=x['old'];v['after_forms']=x['new'];v['decision']='change';v['rationale']='Återställer avslutande skiljetecken enligt källtexten och bevarar versionsmärkningen exakt.'
d['changes_proposed']=sum(y['decision']=='change' for y in d['rows']);rp.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
po=polib.pofile(str(root/'batch-2901-2950.sv.po'))
for x in changes:
 v=next(e for e in po if e.msgctxt==rows[x['row']-1]['resource_string_id']);v.msgstr=x['new']['other']
po.save(str(root/'batch-2901-2950.sv.po'))
(root/'batch-2901-targets.txt').write_text('\n'.join(e.msgstr for e in po)+'\n')
vp=root/'batch-2901-2950-live-verification.json';v=json.loads(vp.read_text())
for x in changes:
 q=next(y for y in v['rows'] if y['row']==x['row']);q['live_forms']=x['new']
vp.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'corrected':len(changes),'live_verified':len(changes)},ensure_ascii=False))
