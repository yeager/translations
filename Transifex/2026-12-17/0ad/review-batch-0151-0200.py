import json
from pathlib import Path
import polib, requests
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text())
sel=rows[150:200]
fixes={
 166:('Kambyses II','NE:s svenska uppslagsord använder formen Kambyses II.'),
 178:('Gruvorna i Laureion i Attika gav Aten stora mängder silver, som användes för att prägla det berömda och högt värderade myntet ”den atenska ugglan”.','Sätter myntets namn inom svenska citattecken så att det inte läses som en beskrivning av en uggla.'),
 185:('Kallias','Svensk namnform enligt NE.'),
 187:('Kimon','Svensk namnform enligt NE.'),
 191:('Konon','Kontrollerad svensk namnform; motsvarar källans namn.'),
 196:('Nikias','Etablerad svensk namnform i svensk historisk litteratur.'),
 198:('Peisistratos','Svensk namnform enligt NE.'),
}
review=[];changes=[]
for i,r in enumerate(sel,151):
 src=r['source'].get('other',''); before=r['target'].get('other','')
 if i in fixes: after,reason=fixes[i]; decision='change'
 else: after=before;reason='Radgranskad mot källtexten: betydelsen är korrekt och svenskan, terminologin, skiljetecknen, formateringen och platshållarna fungerar i sammanhanget.';decision='keep'
 item={'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source':src,'before':before,'after':after,'decision':decision,'rationale':reason}
 review.append(item)
 if decision=='change':changes.append(item.copy())
(root/'line-review-0151-0200.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[151,200],'rows_reviewed':len(review),'changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:
 e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=x['source'],msgstr=x['after'])
 if '%(' in x['source']:e.flags.append('python-format')
 po.append(e)
po.save(str(root/'batch-0151-0200.sv.po'))
E={line.split('=',1)[0]:line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in line and not line.startswith('#')}
s=requests.Session();s.headers.update({'Authorization':'Bearer '+E['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
readback=[];patches=0
for x in changes:
 url='https://rest.api.transifex.com/resource_translations/'+x['translation_id']
 g=s.get(url,timeout=60);g.raise_for_status();attrs=g.json()['data']['attributes'];live=(attrs.get('strings') or {}).get('other','')
 if live==x['after']:
  if attrs.get('reviewed') is not True:
   p=s.patch(url,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'reviewed':True}}},timeout=60);p.raise_for_status();patches+=1
 elif live==x['before']:
  p=s.patch(url,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':{'other':x['after']},'reviewed':True}}},timeout=60);p.raise_for_status();patches+=1
 else:raise RuntimeError('Preflight conflict at row '+str(x['row']))
 g=s.get(url,timeout=60);g.raise_for_status();attrs=g.json()['data']['attributes'];got=(attrs.get('strings') or {}).get('other','')
 if got!=x['after']:raise RuntimeError('Readback mismatch at row '+str(x['row']))
 if attrs.get('reviewed') is not True:raise RuntimeError('Reviewed status mismatch at row '+str(x['row']))
 rows[x['row']-1]['target']={'other':got}
 readback.append({'row':x['row'],'translation_id':x['translation_id'],'before':x['before'],'after':x['after'],'readback':got,'verified':True,'patch_sent_this_script':got!=x['before'],'reviewed_flag':attrs.get('reviewed'),'rationale':x['rationale']})
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(root/'line-review-0151-0200-readback.json').write_text(json.dumps({'project_id':'o:wildfire-games:p:0ad','rows_read_back':len(readback),'patches_sent':patches,'verified':sum(x['verified'] for x in readback),'changes':readback},ensure_ascii=False,indent=2)+'\n')
(root/'batch-0151-targets.txt').write_text('\n'.join(x['after'] for x in changes)+'\n')
print(json.dumps({'rows_reviewed':len(review),'changes':len(changes),'patches_sent':patches,'readback_verified':sum(x['verified'] for x in readback)}))
