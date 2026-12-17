import json
from pathlib import Path
import polib, requests
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text());sel=rows[300:350]
fixes={
 312:('Antipatros','NE uses the Greek form Antipatros for this Macedonian general.'),
 313:('Filip IV','Swedish historical form for the Macedonian king, consistent with NE’s Filip V.'),
 314:('Lysimachos','NE uses the Greek form Lysimachos.'),
 316:('Antigonos II Gonatas','NE uses Antigonos II (Gonatas).'),
 317:('Demetrios II Aitolikos','Uses the Swedish/Greek form Demetrios and the Greek transliteration of the epithet; NE identifies this ruler as Demetrios II.'),
 318:('Filip V','Swedish historical form, as used by NE.'),
 320:('Krateros','NE uses the Greek form Krateros.'),
 322:('Lysandros','NE uses the Greek form Lysandros.'),
 340:('Ptolemaios Epifanes','NE uses this Swedish form.'),
 341:('Ptolemaios Filometor','NE uses this Swedish form.'),
 346:('Berenike Filopater','Uses Swedish form Berenike and Swedish transliteration of the epithet.'),
 347:('Kleopatra Tryfaina','Uses the established Swedish form Kleopatra and Swedish transliteration of the Greek epithet.'),
 348:('Berenike Epifaneia','Uses Swedish forms of the name and Greek epithet.'),
 349:('Kleopatra Filopater','Uses the Swedish form Kleopatra and Swedish transliteration of the Greek epithet.'),
}
review=[];changes=[]
for i,r in enumerate(sel,301):
 src=r['source'].get('other','');before=r['target'].get('other','')
 if i in fixes:after,reason=fixes[i];decision='change'
 else:after=before;reason='Radgranskad mot källtexten: betydelsen är korrekt och svenskan, terminologin, skiljetecknen, formateringen och platshållarna fungerar i sammanhanget.';decision='keep'
 item={'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source':src,'before':before,'after':after,'decision':decision,'rationale':reason};review.append(item)
 if decision=='change':changes.append(item.copy())
(root/'line-review-0301-0350.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[301,350],'rows_reviewed':len(review),'changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:
 e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=x['source'],msgstr=x['after'])
 if '%(' in x['source']:e.flags.append('python-format')
 po.append(e)
po.save(str(root/'batch-0301-0350.sv.po'))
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
(root/'line-review-0301-0350-readback.json').write_text(json.dumps({'project_id':'o:wildfire-games:p:0ad','rows_read_back':len(readback),'patches_sent':patches,'verified':sum(x['verified'] for x in readback),'changes':readback},ensure_ascii=False,indent=2)+'\n')
(root/'batch-0301-targets.txt').write_text('\n'.join(x['after'] for x in changes)+'\n')
print(json.dumps({'rows_reviewed':len(review),'changes':len(changes),'patches_sent':patches,'readback_verified':sum(x['verified'] for x in readback)}))
