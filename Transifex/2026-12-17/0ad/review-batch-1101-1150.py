import json
from pathlib import Path
import polib, requests
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text());sel=rows[1100:1150]
fixes={
 1109:('Insamlare (nu/max)','Recasts the compact tooltip heading in natural Swedish.'),
 1122:('Slå larm!','The source button starts the nearby-unit refuge alarm; “slå larm” is idiomatic Swedish.'),
 1127:('Ta ut närliggande medborgare.','The source is a garrison-unload action; fixes the incorrect word order and makes the action’s object explicit.'),
 1128:('Ta ut närliggande handlare.','Uses a natural Swedish verb for removing traders from a garrison.'),
 1129:('Ta ut närliggande sårbara enheter.','Uses a natural Swedish verb for removing units from a garrison.'),
 1130:('Standardformationen är inaktiverad.','Adds the required definite article.'),
 1131:('Högerklicka för att inaktivera standardformationen.','Removes the unidiomatic noun chain “funktionen standardformation”.'),
 1133:('Högerklicka för att ange den som standardformation.','Uses the natural Swedish pronoun and verb for setting the selected formation as default.'),
 1134:('Ta ut %(name)s','The source is specifically the garrison panel; “ta ut” describes removing the named unit from it.'),
 1135:('Klicka för att ta ut en enhet. Skiftklicka för att ta ut alla enheter av den här typen.','Clarifies what is unloaded and replaces the awkward “alla av denna typ”.'),
 1139:('Avbryt nedpackning','Uses the standard compound “nedpackning”.'),
 1141:('Den automatiska kön försöker träna den här enheten senare.','Replaces vague “detta objekt” with the queued unit shown by this training-queue tooltip, and removes unnecessary future/modal wording.'),
 1144:('%(number)s objekt av klassen %(class)s','Uses clear Swedish for the engine entity class while preserving the class placeholder.'),
 1149:('Uppgradera till %(primaryName)s (%(secondaryName)s). %(tooltip)s','Removes the gendered indefinite article before a dynamic name whose grammatical gender varies.'),
 1150:('Uppgradera till %(primaryName)s (%(secondaryName)s).','Removes the gendered indefinite article before a dynamic name whose grammatical gender varies.'),
}
review=[];changes=[]
for i,r in enumerate(sel,1101):
 src=r['source'].get('other','');before=r['target'].get('other','')
 if i in fixes:after,reason=fixes[i]
 else:after=before;reason='Radgranskad mot källtext, källkod där relevant och äldre granskning i github/yeager/translations; betydelse, idiomatisk svenska, termval, skiljetecken och formatering fungerar.'
 dec='change' if after!=before else 'keep';x={'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source':src,'before':before,'after':after,'decision':dec,'rationale':reason,'previous_review_in_translations':True}
 if len(r.get('source') or {})>1:
  x['source_forms']=r['source'];x['before_forms']=r['target'];x['after_forms']={k:(after if i in fixes else r['target'].get(k,'')) for k in r['source']}
 review.append(x)
 if dec=='change':changes.append(x.copy())
(root/'line-review-1101-1150.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[1101,1150],'rows_reviewed':50,'previous_work_check':'Compared against 0AD/0ad-ingame-sv-reviewed-20261011.po in github/yeager/translations. This batch overlaps the prior review; corrections are limited to verified grammar, terminology, and source-context errors.','changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','Plural-Forms':'nplurals=2; plural=(n != 1);','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:
 if x.get('source_forms'):
  e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=x['source_forms']['one'],msgid_plural=x['source_forms']['other'],msgstr_plural={0:x['after_forms']['one'],1:x['after_forms']['other']})
 else:e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=x['source'],msgstr=x['after'])
 if '%(' in x['source']:e.flags.append('python-format')
 po.append(e)
po.save(str(root/'batch-1101-1150.sv.po'))
env={line.split('=',1)[0]:line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in line and not line.startswith('#')}
s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
readback=[];patches=0
for x in changes:
 url='https://rest.api.transifex.com/resource_translations/'+x['translation_id']
 g=s.get(url,timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];live_forms=a.get('strings') or {};live=live_forms.get('other','')
 before_forms=x.get('before_forms') or {'other':x['before']};after_forms=x.get('after_forms') or {'other':x['after']}
 if live_forms==before_forms:
  p=s.patch(url,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':after_forms,'reviewed':True}}},timeout=60);p.raise_for_status();patches+=1
 elif live_forms==after_forms:
  if a.get('reviewed') is not True:
   p=s.patch(url,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'reviewed':True}}},timeout=60);p.raise_for_status();patches+=1
 else: raise RuntimeError(f"Snapshot conflict before write at row {x['row']}: {live_forms!r}")
 g=s.get(url,timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];got_forms=a.get('strings') or {};got=got_forms.get('other','')
 if got_forms!=after_forms or a.get('reviewed') is not True:raise RuntimeError(f"Readback mismatch row {x['row']}")
 rows[x['row']-1]['target']=got_forms;rows[x['row']-1]['reviewed_flag']=True
 readback.append({'row':x['row'],'translation_id':x['translation_id'],'before':x['before'],'after':x['after'],'before_forms':before_forms,'after_forms':after_forms,'readback_forms':got_forms,'readback':got,'verified':True,'reviewed_status_readback_verified':True,'rationale':x['rationale']})
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(root/'line-review-1101-1150-readback.json').write_text(json.dumps({'project_id':'o:wildfire-games:p:0ad','rows_read_back':len(readback),'patches_sent':patches,'verified':len(readback),'reviewed_status_verified':len(readback),'changes':readback},ensure_ascii=False,indent=2)+'\n')
(root/'batch-1101-targets.txt').write_text('\n'.join(x['after'] for x in changes)+'\n')
print(json.dumps({'rows_reviewed':50,'changes':len(changes),'patches_sent':patches,'readback_verified':len(readback),'reviewed_status_verified':len(readback)}))
