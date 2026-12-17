import json
from pathlib import Path
import polib, requests
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text());sel=rows[350:400]
fixes={
 351:('Kleopatra II Filometora Soteira','Uses the Swedish forms Kleopatra and Filometor-family transliteration, consistent with NE’s Ptolemaic names.'),
 352:('Arsinoë IV','NE uses Arsinoë.'),
 353:('Arsinoë II','NE uses Arsinoë.'),
 358:('Romarna använde ofta testudoformationen (sköldpaddsformationen) som försvar: legionärerna ställde upp i en ihålig fyrkant med tolv man på varje sida och så tätt att sköldarna överlappade som fiskfjäll.','Restores “hollow” and “fish scales” and gives a clear Swedish explanation of the named formation.'),
 362:('Spjutmän eller svärdsmän av elitgrad kan befordras till mästarcenturioner.','Replaces the awkward compound “elitrankade” with natural Swedish while preserving the choice between unit types.'),
 376:('Antiochos I Soter','NE uses Antiochos I.'),
 377:('Antiochos II Theos','Uses Swedish form Antiochos.'),
 381:('Antiochos V Eupator','Uses Swedish form Antiochos.'),
 382:('Demetrios I Soter','NE uses Demetrios.'),
 384:('Antiochos VI Dionysos','Uses Swedish forms Antiochos and Dionysos.'),
 385:('Diodotos Tryfon','NE uses Diodotos; uses Swedish transliteration Tryfon.'),
 386:('Antiochos VII Sidetes','NE uses Antiochos VII Sidetes.'),
 388:('Kleopatra Thea','Uses Swedish form Kleopatra.'),
 390:('Antiochos VIII Grypos','Uses Swedish form Antiochos.'),
 391:('Antiochos IX Kyzikenos','Uses Swedish form Antiochos and Greek transliteration of the epithet.'),
 393:('Antiochos X Eusebes','Uses Swedish form Antiochos.'),
 394:('Demetrios III Eukairos','Uses Swedish form Demetrios and Greek form of the epithet.'),
 395:('Antiochos XI Epifanes','Uses Swedish form Antiochos and Swedish transliteration Epifanes.'),
 396:('Filip I Filadelfos','Uses Swedish historical form Filip and Swedish transliteration Filadelfos.'),
 397:('Antiochos XII Dionysos','Uses Swedish forms Antiochos and Dionysos.'),
 399:('Antiochos XIII Asiaticus','Uses Swedish form Antiochos.'),
 400:('Filip II Filoromaios','Uses Swedish historical form Filip and Greek transliteration of the epithet.'),
}
review=[];changes=[]
for i,r in enumerate(sel,351):
 src=r['source'].get('other','');before=r['target'].get('other','')
 if i in fixes:after,reason=fixes[i];decision='change' if after!=before else 'keep'
 else:after=before;reason='Radgranskad mot källtexten: betydelsen är korrekt och svenskan, terminologin, skiljetecknen, formateringen och platshållarna fungerar i sammanhanget.';decision='keep'
 item={'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source':src,'before':before,'after':after,'decision':decision,'rationale':reason};review.append(item)
 if decision=='change':changes.append(item.copy())
(root/'line-review-0351-0400.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[351,400],'rows_reviewed':len(review),'changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:
 e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=x['source'],msgstr=x['after'])
 if '%(' in x['source']:e.flags.append('python-format')
 po.append(e)
po.save(str(root/'batch-0351-0400.sv.po'))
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
 rows[x['row']-1]['target']={'other':got};rows[x['row']-1]['reviewed_flag']=True
 readback.append({'row':x['row'],'translation_id':x['translation_id'],'before':x['before'],'after':x['after'],'readback':got,'verified':True,'patch_sent_this_script':got!=x['before'],'reviewed_flag':True,'reviewed_status_readback_verified':True,'rationale':x['rationale']})
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(root/'line-review-0351-0400-readback.json').write_text(json.dumps({'project_id':'o:wildfire-games:p:0ad','rows_read_back':len(readback),'patches_sent':patches,'verified':sum(x['verified'] for x in readback),'reviewed_status_verified':sum(x['reviewed_status_readback_verified'] for x in readback),'changes':readback},ensure_ascii=False,indent=2)+'\n')
(root/'batch-0351-targets.txt').write_text('\n'.join(x['after'] for x in changes)+'\n')
(root/'source-evidence-0351-0400.json').write_text(json.dumps({'sources':[{'url':'https://www.ne.se/uppslagsverk/encyklopedi/lang/seleukidiska-riket','supports':'Antiochos, Seleukos, Demetrios and related Swedish forms.'},{'url':'https://www.ne.se/uppslagsverk/encyklopedi/lang/ptolemaios-ii-filadelfos','supports':'Ptolemaios, Arsinoë, and Filadelfos forms.'},{'url':'https://www.ne.se/uppslagsverk/skola/avancerad/antiochos-vii','supports':'Antiochos VII Sidetes.'},{'url':'https://www.ne.se/uppslagsverk/skola/avancerad/kleopatra-vii','supports':'Kleopatra form.'}]},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'rows_reviewed':len(review),'changes':len(changes),'patches_sent':patches,'readback_verified':sum(x['verified'] for x in readback),'reviewed_status_verified':sum(x['reviewed_status_readback_verified'] for x in readback)}))
