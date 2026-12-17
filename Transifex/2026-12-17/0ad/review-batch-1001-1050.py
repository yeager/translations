import json
from pathlib import Path
import polib, requests
root = Path(__file__).parent
rows = json.loads((root / 'current-rows.json').read_text())
sel = rows[1000:1050]
fixes = {
 1005: ('Utvecklarpanelen öppnades.', 'Source code confirms this names the developer GUI panel; “overlay” here is the panel, not an item placed over the game view.'),
 1006: ('Utvecklarpanelen stängdes.', 'Uses the same precise panel name as the matching open notification.'),
 1007: ('Styr alla enheter', 'The source sends the control-all command and applies to all units; “kontrollera soldater” changes both the verb and scope.'),
 1009: ('Visa tillståndet för markerad enhet', 'Source code says this displays the state data of the first selected entity, not a selection/marking status.'),
 1010: ('Överlägg för sökvägsberäkning', 'Localizes “pathfinder” as the pathfinding calculation shown by this debug overlay.'),
 1011: ('Överlägg för hierarkisk sökvägsberäkning', 'Localizes pathfinder and retains the hierarchical distinction shown by the corresponding debug overlay.'),
 1013: ('Överlägg för enhetsrörelse', 'Uses natural Swedish word order for the overlay showing unit motion.'),
 1016: ('Begränsa kamerans rörelse', 'Names the camera movement that the source setting constrains.'),
 1017: ('Visa hela kartan', 'This cheat reveals the map; “avslöja karta” is an unnatural literal rendering.'),
 1020: ('Befordra valda enheter', 'Matches “units”; “soldater” narrows the source scope.'),
 1021: ('Aktivera utsållning', 'Uses a Swedish rendering of rendering culling, rather than the forestry sense of “gallring”.'),
 1022: ('Lås kameran för utsållning', 'Clarifies that this is the camera used for rendering culling.'),
 1023: ('Visa kamerans synvolym', 'Uses a clear Swedish term for the camera frustum volume.'),
 1024: ('Visa skuggornas synvolym', 'Uses a clear Swedish term for the shadow frustum volume.'),
 1025: ('Renderingsfelsökningsläge: inaktiverat', 'Repairs the awkward noun chain and makes the disabled mode explicit.'),
 1026: ('Renderingsfelsökningsläge: AO', 'Makes the dropdown value structure natural while preserving the standard AO acronym.'),
 1027: ('Renderingsfelsökningsläge: alfa', 'Repairs the awkward noun chain and uses Swedish spelling for alpha.'),
 1028: ('Renderingsfelsökningsläge: anpassat', 'Repairs the ungrammatical adjective and clarifies the mode value.'),
 1044: ('Tid tills vapenvilan upphör: %(time)s.', 'Corrects the missing “s” in “tills” and gives the ceasefire a definite form.'),
 1047: ('Ingen', '“None” is a singular status option here; “Inga” is plural.')
}
review=[]; changes=[]
for i,r in enumerate(sel,1001):
 src=r['source'].get('other',''); before=r['target'].get('other','')
 if i in fixes: after,reason=fixes[i]
 else: after=before; reason='Radgranskad mot källtext och källkod där sådan finns; svensk betydelse, termval, skiljetecken och formatering fungerar. Jämförd med tidigare granskning i github/yeager/translations.'
 dec='change' if after != before else 'keep'
 x={'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source':src,'before':before,'after':after,'decision':dec,'rationale':reason,'previous_review_in_translations':True}
 review.append(x)
 if dec=='change': changes.append(x.copy())
(root/'line-review-1001-1050.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[1001,1050],'rows_reviewed':50,'previous_work_check':'Compared against 0AD/0ad-ingame-sv-reviewed-20261011.po in yeager/translations; this batch overlaps the previously reviewed ingame source file. Reopened only entries with demonstrable semantic, terminology, or Swedish-language faults.','changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile(); po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:
 e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=x['source'],msgstr=x['after'])
 if '%(' in x['source']: e.flags.append('python-format')
 po.append(e)
po.save(str(root/'batch-1001-1050.sv.po'))
# Before writes, confirm the Transifex copy still matches our exact reviewed snapshot.
env={line.split('=',1)[0]:line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in line and not line.startswith('#')}
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
for x in review:
 g=s.get('https://rest.api.transifex.com/resource_translations/'+x['translation_id'],timeout=60); g.raise_for_status(); a=g.json()['data']['attributes']
 live=(a.get('strings') or {}).get('other','')
 if live != x['before']:
  raise RuntimeError(f"Snapshot conflict before write at row {x['row']}: {live!r}")
# Submit every correction as soon as the batch review is complete, with reviewed status.
readback=[]; patches=0
for x in changes:
 url='https://rest.api.transifex.com/resource_translations/'+x['translation_id']
 p=s.patch(url,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':{'other':x['after']},'reviewed':True}}},timeout=60); p.raise_for_status(); patches+=1
 g=s.get(url,timeout=60); g.raise_for_status(); a=g.json()['data']['attributes']; got=(a.get('strings') or {}).get('other','')
 if got != x['after'] or a.get('reviewed') is not True: raise RuntimeError(f"Readback mismatch row {x['row']}")
 rows[x['row']-1]['target']={'other':got}; rows[x['row']-1]['reviewed_flag']=True
 readback.append({'row':x['row'],'translation_id':x['translation_id'],'before':x['before'],'after':x['after'],'readback':got,'verified':True,'reviewed_status_readback_verified':True,'rationale':x['rationale']})
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(root/'line-review-1001-1050-readback.json').write_text(json.dumps({'project_id':'o:wildfire-games:p:0ad','rows_read_back':len(readback),'patches_sent':patches,'verified':len(readback),'reviewed_status_verified':len(readback),'changes':readback},ensure_ascii=False,indent=2)+'\n')
(root/'batch-1001-targets.txt').write_text('\n'.join(x['after'] for x in changes)+'\n')
print(json.dumps({'rows_reviewed':50,'changes':len(changes),'patches_sent':patches,'readback_verified':len(readback),'reviewed_status_verified':len(readback)}))
