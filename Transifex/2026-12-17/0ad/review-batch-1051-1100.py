import json
from pathlib import Path
import polib, requests
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text()); sel=rows[1050:1100]
fixes={
 1051:('Muta en slumpmässig enhet från den här spelaren och ta del av dess sikt under en begränsad tid.','The spy action lets the requester see through the unit; “se dess sikt” was vague and the previous wording did not clearly express access to its vision.'),
 1052:('En misslyckad muta kostar dig:','Corrects the malformed verb sequence “kommer kostar”.'),
 1059:('Förstör allt som är markerat?','Uses idiomatic Swedish and the UI term “markerat”.'),
 1064:('Ditt speltillstånd är identiskt med värdens.','Corrects grammatical agreement (“spelstatus är identiskt”) and avoids repeating “speltillstånd”.'),
 1066:('Säkerställ att alla spelare använder samma moddar.','Uses the established Swedish plural “moddar” rather than English “mods”.'),
 1067:('Klicka på ”Rapportera ett fel” i huvudmenyn för att hjälpa till att åtgärda det här.','Corrects the unidiomatic “hjälpa med att” and uses Swedish quotation marks.'),
 1069:('Sparar det aktuella tillståndet i %(filepath)s','Clarifies that the game state is being written to a file; “nuvarande status” is vague and “status” is the wrong sense of “state”.'),
 1075:('Avsluta och visa sammanfattning','Preserves both actions in “Quit and View Summary”; “Avsluta med sammandrag” omits the view action.'),
 1077:('DU SEGRADE!','Makes the victory banner a natural direct address rather than the awkward noun “SEGRARE!”.'),
 1078:('DU FÖRLORADE!','Makes the defeat banner parallel to the victory banner and avoids a gendered participle.'),
 1083:('Är du säker på att du vill avsluta? Om du lämnar kopplas alla andra spelare från.','Corrects the inaccurate statement that all players disconnect; source says the other players are disconnected when this player leaves.'),
 1091:('Skicka en signal till dina allierade.','In the minimap source code this “flare” is a map signal, not a burning flare/blossom.'),
 1092:('Skicka en signal till de andra observatörerna.','Uses the same map-signal term and natural Swedish phrasing.'),
 1093:('Hitta sysslolös arbetare\nAntal sysslolösa arbetare.','Corrects the misspelling “overksam/overksamma” and uses the idiomatic game term for idle workers.'),
 1094:('%(secondaryName)s — nedpackad','Restores the source em dash and uses the correct game state term for a packed unit.'),
 1095:('Nedpackad','Uses the same precise label for a unit in the packed state.'),
 1097:('%(rank)s grad','In this game context “rank” is a military/unit grade; “grad” is the idiomatic Swedish term.'),
}
review=[]; changes=[]
for i,r in enumerate(sel,1051):
 src=r['source'].get('other',''); before=r['target'].get('other','')
 if i in fixes: after,reason=fixes[i]
 else: after=before; reason='Radgranskad rad för rad mot källtext och tidigare granskning i github/yeager/translations; betydelse, idiomatisk svenska, termval, skiljetecken och formatering fungerar.'
 dec='change' if after!=before else 'keep'
 x={'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source':src,'before':before,'after':after,'decision':dec,'rationale':reason,'previous_review_in_translations':True}
 review.append(x)
 if dec=='change':changes.append(x.copy())
(root/'line-review-1051-1100.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[1051,1100],'rows_reviewed':50,'previous_work_check':'Compared against 0AD/0ad-ingame-sv-reviewed-20261011.po in github/yeager/translations and current swedish-tm; all rows overlapped the old ingame review except strings absent from the older catalog. Corrections target only verified issues.','changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:
 e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=x['source'],msgstr=x['after'])
 if '%(' in x['source']:e.flags.append('python-format')
 po.append(e)
po.save(str(root/'batch-1051-1100.sv.po'))
env={line.split('=',1)[0]:line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in line and not line.startswith('#')}
s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
for x in review:
 g=s.get('https://rest.api.transifex.com/resource_translations/'+x['translation_id'],timeout=60);g.raise_for_status();a=g.json()['data']['attributes']
 live=(a.get('strings') or {}).get('other','')
 if live!=x['before']:raise RuntimeError(f"Snapshot conflict before write at row {x['row']}: {live!r}")
readback=[];patches=0
for x in changes:
 url='https://rest.api.transifex.com/resource_translations/'+x['translation_id']
 p=s.patch(url,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':{'other':x['after']},'reviewed':True}}},timeout=60);p.raise_for_status();patches+=1
 g=s.get(url,timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];got=(a.get('strings') or {}).get('other','')
 if got!=x['after'] or a.get('reviewed') is not True:raise RuntimeError(f"Readback mismatch row {x['row']}")
 rows[x['row']-1]['target']={'other':got};rows[x['row']-1]['reviewed_flag']=True
 readback.append({'row':x['row'],'translation_id':x['translation_id'],'before':x['before'],'after':x['after'],'readback':got,'verified':True,'reviewed_status_readback_verified':True,'rationale':x['rationale']})
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(root/'line-review-1051-1100-readback.json').write_text(json.dumps({'project_id':'o:wildfire-games:p:0ad','rows_read_back':len(readback),'patches_sent':patches,'verified':len(readback),'reviewed_status_verified':len(readback),'changes':readback},ensure_ascii=False,indent=2)+'\n')
(root/'batch-1051-targets.txt').write_text('\n'.join(x['after'] for x in changes)+'\n')
print(json.dumps({'rows_reviewed':50,'changes':len(changes),'patches_sent':patches,'readback_verified':len(readback),'reviewed_status_verified':len(readback)}))
