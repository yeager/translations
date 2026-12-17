import json
from pathlib import Path
import requests
import polib
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text())
sel=rows[50:100]
fixes={69:'Aktiva: %(mods)s',92:'Fel vid filverifiering.\n\n%(technicalDetails)s'}
rationales={
 69:'Active is a heading for a list of multiple active mods, so the Swedish adjective must be plural.',
 92:'Restores the source full stop and replaces the compressed, less natural compound with a clear error label.'
}
review=[];changes=[]
for i,r in enumerate(sel,51):
 src=r['source'].get('other',''); before=r['target'].get('other','')
 after=fixes.get(i,before)
 rationale=rationales.get(i,'Radgranskad mot källtexten: betydelsen är korrekt och svenskan, terminologin, skiljetecknen, formateringen och platshållarna fungerar i sammanhanget.')
 item={'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source':src,'before':before,'after':after,'decision':'change' if after!=before else 'keep','rationale':rationale}
 review.append(item)
 if after!=before: changes.append(item.copy())
(root/'line-review-0051-0100.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[51,100],'rows_reviewed':len(review),'changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:
 e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=x['source'],msgstr=x['after'])
 if '%(' in x['source']:e.flags.append('python-format')
 po.append(e)
po.save(str(root/'batch-0051-0100.sv.po'))
env={}
for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):
  k,v=line.split('=',1);env[k]=v.strip().strip('"').strip("'")
s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
readback=[]
for x in changes:
 url='https://rest.api.transifex.com/resource_translations/'+x['translation_id']
 g=s.get(url,timeout=60);g.raise_for_status();live=g.json()['data']['attributes'].get('strings') or {}
 if live.get('other','')!=x['before']:raise RuntimeError('Preflight conflict at row '+str(x['row']))
 p=s.patch(url,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':{'other':x['after']},'reviewed':True}}},timeout=60);p.raise_for_status()
 g=s.get(url,timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];got=(a.get('strings') or {}).get('other','')
 if got!=x['after']:raise RuntimeError('Readback mismatch at row '+str(x['row']))
 if attrs.get('reviewed') is not True:raise RuntimeError('Reviewed status mismatch at row '+str(x['row']))
 readback.append({'row':x['row'],'translation_id':x['translation_id'],'after':x['after'],'readback':got,'verified':True,'reviewed_flag':a.get('reviewed')})
for x in readback:rows[x['row']-1]['target']={'other':x['readback']}
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(root/'line-review-0051-0100-readback.json').write_text(json.dumps({'project_id':'o:wildfire-games:p:0ad','rows_read_back':len(readback),'verified':sum(x['verified'] for x in readback),'changes':readback},ensure_ascii=False,indent=2)+'\n')
(root/'batch-0051-targets.txt').write_text('\n'.join(x['after'] for x in review if x['row'] in fixes)+'\n')
print(json.dumps({'rows_reviewed':len(review),'changes':len(changes),'readback_verified':sum(x['verified'] for x in readback)}))
