import json
from pathlib import Path
import polib, requests
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text());sel=rows[1150:1200]
fixes={
 1151:('Uppgradera till %(primaryName)s. %(tooltip)s','Removes a gendered indefinite article before an entity name whose grammatical gender varies.'),
 1152:('Uppgradera till %(primaryName)s.','Removes a gendered indefinite article before an entity name whose grammatical gender varies.'),
 1154:({'one':'Kan inte uppgradera medan objektet tränar, forskar eller redan uppgraderas.','other':'Kan inte uppgradera medan alla objekt tränar, forskar eller redan uppgraderas.'},'Reviews both plural forms and replaces the engine term “entitet” with clear Swedish “objekt”.'),
 1160:('Attackera motståndare i närheten, fokusera på angripare och jaga dem så länge de syns.','Corrects the misspelling “medans” and clarifies that units chase while targets remain visible.'),
 1162:('Attackera motståndare i närheten, jaga dem en kort sträcka och återvänd sedan till ursprungspositionen.','Adds the missing object and definite form; clarifies that the unit chases opponents before returning.'),
 1163:('Fly om enheten blir attackerad.','Adds the missing subject and makes the stance description natural Swedish.'),
 1164:('Attackera motståndare inom räckhåll utan att röra sig.','Clarifies that the unit does not move while attacking in range.'),
 1166:('%(changer)s höjer gränsen med %(change)s.','Uses the natural Swedish verb and the common UI term “gräns”.'),
 1167:('%(changer)s sänker gränsen med %(change)s.','Uses the same UI term “gräns” as the matching increase message.'),
 1168:('Kan bara byggas en gång.','Uses the natural Swedish verb for constructing buildings.'),
 1169:({'one':'Kan bara byggas %(limit)s gång.','other':'Kan bara byggas %(limit)s gånger.'},'Reviews both plural forms and replaces the unnecessarily technical “konstrueras” with “byggas”.'),
 1170:({'one':'Kan byggas %(count)s gång till.','other':'Kan byggas %(count)s gånger till.'},'Reviews both plural forms and replaces the unnecessarily technical “konstrueras” with “byggas”.'),
 1188:('Klicka för att välja de grupperade enheterna, dubbelklicka för att fokusera vyn på dem och högerklicka för att upplösa gruppen.','Corrects “soldater” (the source says units), fixes the ungrammatical phrasing, and clarifies that double-click focuses the view.'),
 1190:('%(civ)s\n%(hotkey_civinfo)s: Visa civilisationsöversikt\n%(hotkey_structree)s: Visa byggnadsträd\nKlicka för att återöppna den senast öppnade vyn.','Preserves the shortcuts and line breaks while replacing the awkward repeated passive phrasing.'),
 1200:('Antal insamlare just nu: %(currentGatherers)s','Uses the same Swedish term for gatherers as the reviewed tooltip in this resource and gives the heading natural word order.'),
}
review=[];changes=[]
for i,r in enumerate(sel,1151):
 srcforms=r.get('source') or {}; beforeforms=r.get('target') or {}; src=srcforms.get('other',''); before=beforeforms.get('other','')
 if i in fixes:
  value,reason=fixes[i]
  if isinstance(value,dict): afterforms=value; after=value['other']
  else: afterforms={'other':value};after=value
 else: afterforms=beforeforms.copy();after=before;reason='Radgranskad rad för rad mot källtext, källkod där relevant och äldre granskning i github/yeager/translations; betydelse, idiomatisk svenska, termval, skiljetecken och formatering fungerar.'
 plural=len(srcforms)>1
 if plural and i not in fixes: afterforms=beforeforms.copy()
 decision='change' if afterforms!=beforeforms else 'keep'
 x={'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source':src,'before':before,'after':after,'decision':decision,'rationale':reason,'previous_review_in_translations':True}
 if plural:x.update({'source_forms':srcforms,'before_forms':beforeforms,'after_forms':afterforms,'plural_forms_reviewed':list(srcforms)})
 review.append(x)
 if decision=='change':changes.append(x.copy())
(root/'line-review-1151-1200.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[1151,1200],'rows_reviewed':50,'previous_work_check':'Compared against both msgid and msgid_plural in 0AD/0ad-ingame-sv-reviewed-20261011.po in github/yeager/translations; all rows overlap the earlier review. This batch also inspects both Transifex plural categories.','changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','Plural-Forms':'nplurals=2; plural=(n != 1);','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:
 if x.get('source_forms'):
  e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=x['source_forms']['one'],msgid_plural=x['source_forms']['other'],msgstr_plural={0:x['after_forms']['one'],1:x['after_forms']['other']})
 else:e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=x['source'],msgstr=x['after'])
 if '%(' in x['source']:e.flags.append('python-format')
 po.append(e)
po.save(str(root/'batch-1151-1200.sv.po'))
env={line.split('=',1)[0]:line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in line and not line.startswith('#')}
s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
for x in review:
 url='https://rest.api.transifex.com/resource_translations/'+x['translation_id'];g=s.get(url,timeout=60);g.raise_for_status();live=g.json()['data']['attributes'].get('strings') or {}
 if live!=(x.get('before_forms') or {'other':x['before']}):raise RuntimeError(f"Snapshot conflict before write at row {x['row']}: {live!r}")
readback=[];patches=0
for x in changes:
 url='https://rest.api.transifex.com/resource_translations/'+x['translation_id'];beforeforms=x.get('before_forms') or {'other':x['before']};afterforms=x.get('after_forms') or {'other':x['after']}
 g=s.get(url,timeout=60);g.raise_for_status();live=g.json()['data']['attributes'].get('strings') or {}
 if live==beforeforms:
  p=s.patch(url,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':afterforms,'reviewed':True}}},timeout=60);p.raise_for_status();patches+=1
 elif live==afterforms:
  pass
 else:raise RuntimeError(f"Write conflict at row {x['row']}: {live!r}")
 g=s.get(url,timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];got=a.get('strings') or {}
 if got!=afterforms or a.get('reviewed') is not True:raise RuntimeError(f"Readback mismatch row {x['row']}")
 rows[x['row']-1]['target']=got;rows[x['row']-1]['reviewed_flag']=True
 readback.append({'row':x['row'],'translation_id':x['translation_id'],'before':x['before'],'after':x['after'],'before_forms':beforeforms,'after_forms':afterforms,'readback_forms':got,'verified':True,'reviewed_status_readback_verified':True,'rationale':x['rationale']})
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(root/'line-review-1151-1200-readback.json').write_text(json.dumps({'project_id':'o:wildfire-games:p:0ad','rows_read_back':len(readback),'patches_sent':patches,'verified':len(readback),'reviewed_status_verified':len(readback),'changes':readback},ensure_ascii=False,indent=2)+'\n')
# Include every plural form changed in this batch in the language-check input.
targets=[]
for x in changes:
 for f in ('one','other'):
  if f in (x.get('after_forms') or {}):targets.append(x['after_forms'][f])
 else:
  if not x.get('after_forms'):targets.append(x['after'])
(root/'batch-1151-targets.txt').write_text('\n'.join(targets)+'\n')
print(json.dumps({'rows_reviewed':50,'changes':len(changes),'patches_sent':patches,'readback_verified':len(readback),'reviewed_status_verified':len(readback)}))
