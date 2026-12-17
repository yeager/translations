import json
from pathlib import Path
import requests
import polib
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text())
sel=rows[100:150]
fixes={
 112:('Visningsnamn','The UI source defines the mod property “label” as a human-readable name (gui/modmod/modmod.js:14). “Visningsnamn” distinguishes it from the separate internal Name column and follows the Swedish terminology bank for Display Name.'),
 122:('Tjänsten mod.io utvecklas av DBolical, företaget bakom IndieDB och ModDB. De webbplatserna har länge hjälpt till att sprida kännedomen om 0 A.D. och andra oberoende spel! I dag kan vi med mod.io lista och hämta alla moddar som teamet har verifierat. Klicka på Hämta moddar för att prova tjänsten och installera några!','Uses “verifierat” for “verified” to preserve the distinction from the neighbouring disclaimer string, which says that the team has reviewed mods for security flaws.'),
 132:('Aktivera minst en modd för 0 A.D.','The source appears when no mods are enabled (gui/modmod/modmod.js:470–473). Replaces the internal-style “0ad-modd” wording with natural Swedish and preserves the official game name.'),
 142:('Ändra ordningen som moddarna startas i. Den bör följa moddarnas beroenden.','Replaces “motsvara beroenden” with the natural Swedish instruction to order mods according to their dependencies.'),
}
review=[];changes=[]
for i,r in enumerate(sel,101):
 src=r['source'].get('other',''); before=r['target'].get('other','')
 if i in fixes: after,reason=fixes[i]; decision='change'
 else: after=before;reason='Radgranskad mot källtexten: betydelsen är korrekt och svenskan, terminologin, skiljetecknen, formateringen och platshållarna fungerar i sammanhanget.';decision='keep'
 item={'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source':src,'before':before,'after':after,'decision':decision,'rationale':reason}
 review.append(item)
 if decision=='change':changes.append(item.copy())
(root/'line-review-0101-0150.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[101,150],'rows_reviewed':len(review),'changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:
 e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=x['source'],msgstr=x['after'])
 if '%(' in x['source']:e.flags.append('python-format')
 po.append(e)
po.save(str(root/'batch-0101-0150.sv.po'))
env={}
for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):
  k,v=line.split('=',1);env[k]=v.strip().strip('"').strip("'")
s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
readback=[];patches=0
for x in changes:
 url='https://rest.api.transifex.com/resource_translations/'+x['translation_id']
 g=s.get(url,timeout=60);g.raise_for_status();attrs=g.json()['data']['attributes'];live=attrs.get('strings') or {};live_text=live.get('other','')
 if live_text==x['after']:
  if attrs.get('reviewed') is not True:
   p=s.patch(url,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'reviewed':True}}},timeout=60);p.raise_for_status();patches+=1
 elif live_text==x['before']:
  p=s.patch(url,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':{'other':x['after']},'reviewed':True}}},timeout=60);p.raise_for_status();patches+=1
 else:raise RuntimeError('Preflight conflict at row '+str(x['row']))
 g=s.get(url,timeout=60);g.raise_for_status();attrs=g.json()['data']['attributes'];got=(attrs.get('strings') or {}).get('other','')
 if got!=x['after']:raise RuntimeError('Readback mismatch at row '+str(x['row']))
 if attrs.get('reviewed') is not True:raise RuntimeError('Reviewed status mismatch at row '+str(x['row']))
 rows[x['row']-1]['target']={'other':got}
 readback.append({'row':x['row'],'translation_id':x['translation_id'],'before':x['before'],'after':x['after'],'readback':got,'verified':True,'patch_sent_this_script':got!=x['before'],'reviewed_flag':attrs.get('reviewed'),'rationale':x['rationale']})
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(root/'line-review-0101-0150-readback.json').write_text(json.dumps({'project_id':'o:wildfire-games:p:0ad','rows_read_back':len(readback),'patches_sent':patches,'verified':sum(x['verified'] for x in readback),'changes':readback},ensure_ascii=False,indent=2)+'\n')
(root/'batch-0101-targets.txt').write_text('\n'.join(x['after'] for x in changes)+'\n')
(root/'source-evidence-0101-0150.json').write_text(json.dumps({'project':'0 A.D.','references':[{'path':'binaries/data/mods/mod/gui/modmod/modmod.js','lines':'8-17','finding':'The mod property label is explicitly described as a human-readable name.','url':'https://gitea.wildfiregames.com/0ad/0ad/src/branch/main/binaries/data/mods/mod/gui/modmod/modmod.js#L14'},{'path':'binaries/data/mods/mod/gui/modmod/modmod.js','lines':'470-473','finding':'The “Enable at least 0ad mod” message is displayed when no mods are enabled.','url':'https://gitea.wildfiregames.com/0ad/0ad/src/branch/main/binaries/data/mods/mod/gui/modmod/modmod.js#L470'}]},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'rows_reviewed':len(review),'changes':len(changes),'patches_sent':patches,'readback_verified':sum(x['verified'] for x in readback)}))
