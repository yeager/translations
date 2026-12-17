import json
from pathlib import Path
import polib,requests
root=Path(__file__).parent;rows=json.loads((root/'current-rows.json').read_text());review=[];changes=[]
fixes={
1652:('  hotkey.session.queue + Högerklick – Lägg ordern för förflyttning, byggande, resursinsamling och liknande i kön','Corrects the mistranslated “gather” and makes clear that the order is queued.'),
1653:('  hotkey.session.pushorderfront + Högerklick – Modifierartangent som placerar valfri order först i kön','Uses a clear term for the modifier key and removes redundant “orderkö”.'),
1654:('  hotkey.session.orderone + Högerklick – Ge en enhet i markeringen en order att förflytta sig, bygga, samla in resurser eller liknande och avmarkera den. Används för att snabbt skicka iväg enheter på särskilda uppdrag','Clarifies what “gather” means and repairs the awkward coordination.'),
1655:('  hotkey.session.batchtrain + Vänsterklick när enheter tränas – Lägg till enheter i omgångar (fem åt gången som standard; storleken kan ändras i inställningarna)','Specifies that units are added and clarifies the default batch size.'),
1656:('  hotkey.selection.add + Vänsterklick eller dra med vänster musknapp över en enhet på kartan – Lägg till enheten i markeringen','Replaces unnatural “vänsterdrag” with an explicit mouse action.'),
1657:('  hotkey.selection.remove + Vänsterklick eller dra med vänster musknapp över en enhet på kartan – Ta bort enheten från markeringen','Uses the same precise mouse wording as the paired add command.'),
1659:('  hotkey.selection.nonmilitaryonly + Dra med vänster musknapp över enheter på kartan – Markera bara civila enheter','Corrects the source mismatch: it is a drag, not a click-and-drag; “non-military” is clearer as “civila” here.'),
1662:('  hotkey.selection.singleselection – Modifierartangent för att välja enheter en och en i stället för i formationer','Replaces the incomplete calque “per formation” with natural Swedish.'),
1663:('  Högerklicka när en eller flera byggnader är markerade – Ange en samlingspunkt för enheter som skapas i eller lämnar garnisonen i den byggnaden','Uses the established “samlingspunkt” term and repairs the awkward parenthetical plural.'),
1664:('  hotkey.session.garrison + Högerklick när en eller flera enheter är markerade – Stationera enheterna (om markören är över en egen eller allierad byggnad)','Clarifies the optional plural while preserving the game term.'),
1665:('  hotkey.session.attack + Högerklick när en eller flera enheter är markerade – Attackera i stället för att utföra en annan åtgärd','Restores the missing shortcut ID and makes the action sentence natural.'),
1666:('  hotkey.session.attackmove + Högerklick när en eller flera enheter är markerade – Attackera under förflyttning (som standard väljs alla fientliga enheter och byggnader längs vägen som mål)','Clarifies the game command and preserves the default target behavior.'),
1667:('  hotkey.session.attackmoveUnit + Högerklick när en eller flera enheter är markerade – Attackera under förflyttning (endast enheter längs vägen väljs som mål)','Restores the omitted shortcut ID and distinguishes this variant.'),
1668:('  hotkey.session.capture + Högerklick när en eller flera enheter är markerade – Erövra i stället för att utföra en annan åtgärd','Clarifies the optional plural and keeps the capture action distinct from attack.'),
1669:('  hotkey.session.snaptoedges + Flytta musen nära byggnader – Rikta in den nya byggnaden mot en närliggande byggnad','Corrects the inaccurate “parallellt” rendering of alignment.'),
1670:('  hotkey.session.flare + Högerklick – Skicka en signal till dina allierade','Uses the verified 0 A.D. term “signal” for a map flare, not “fackla”.'),
1672:('  hotkey.session.gui.toggle – Visa eller dölj gränssnittet','Explains what toggling the GUI does.'),
1673:('  hotkey.session.devcommands.toggle – Visa eller dölj utvecklaröverlägget (med utvecklaralternativ)','Restores the source’s overlay concept and explains the toggle.'),
1674:('  hotkey.wireframe – Växla trådmodellsläge (tryck en gång för att visa trådmodeller ovanpå de texturerade modellerna, två gånger för att visa trådmodeller färgade med texturerna och tre gånger för att återgå till normalt texturerat läge)','Restores the missing hotkey ID, uses the established “trådmodell” term, and clarifies all three states.'),
1675:('  hotkey.silhouettes – Visa eller dölj enhetssilhuetter (kan förbättra prestandan något)','Replaces the English borrowing “prestandaboost” and explains toggle.'),
1676:('  hotkey.session.diplomacycolors – Visa eller dölj diplomatifärger','Clarifies the toggle action.'),
1677:('  hotkey.session.toggleattackrange – Visa eller dölj attackräckvidden för markerade enheter och byggnader','Replaces the awkward slash construction and clarifies the visualized property.'),
1678:('  hotkey.session.toggleaurasrange – Visa eller dölj aurornas räckvidd för markerade enheter och byggnader','Repairs the awkward “auraräckvidd” compound.'),
1679:('  hotkey.session.togglehealrange – Visa eller dölj räckvidden för markerade enheters läkande förmåga','Replaces the clumsy “läkningsräckvidd” with a clear description.'),
1680:('[font="sans-bold-14"]Kamerastyrning[font="sans-14"]','Uses a natural Swedish heading for camera controls.'),
1687:('  hotkey.camera.rotate.cw – Rotera kameran medurs runt terrängen','Corrects the missing definite form.'),
1688:('  hotkey.camera.rotate.ccw – Rotera kameran moturs runt terrängen','Corrects the missing definite form.'),
1689:('  hotkey.camera.rotate.wheel.cw – Rotera kameran medurs runt terrängen','Corrects the missing definite form.'),
1690:('  hotkey.camera.rotate.wheel.ccw – Rotera kameran moturs runt terrängen','Corrects the missing definite form.'),
1693:('  hotkey.camera.zoom.in, hotkey.camera.zoom.wheel.in – Zooma in (håll tangenten nedtryckt för att fortsätta zooma)','Uses natural Swedish for a held key.'),
1694:('  hotkey.camera.zoom.out, hotkey.camera.zoom.wheel.out – Zooma ut (håll tangenten nedtryckt för att fortsätta zooma)','Uses the same precise wording as the paired zoom-in instruction.'),
1695:('  hotkey.camera.pan – Håll tangenten nedtryckt och flytta musen för att panorera','Clarifies that the pan control is held while moving the mouse.'),
1699:('  Dra med vänster musknapp – Rotera byggnaden med musen (fundamentet placeras när du släpper musknappen)','Replaces “vänsterdrag” with a clear instruction.'),
}
for i,r in enumerate(rows[1650:1700],1651):
 src=r['source'];before=r['target'];after=before.copy(); rationale='Radgranskad mot källtext, tidigare granskad manual i github/yeager/translations och svensk TM; tangentbords-ID:n, spelterminologi, grammatik och interpunktion kontrollerade.'
 if i in fixes:value,rationale=fixes[i];after={'other':value}
 review.append({'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source_forms':src,'before_forms':before,'after_forms':after,'decision':'change' if after!=before else 'keep','rationale':rationale,'previous_work_check':'Compared against archived reviewed manual PO and 0 A.D. root TM; all shortcut IDs checked.'})
 if after!=before:changes.append(review[-1])
(root/'line-review-1651-1700.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[1651,1700],'rows_reviewed':50,'previous_work_check':'Compared with github/yeager/translations/0AD/0ad-manual-sv-reviewed-20261011.po and current TM, critically reviewing prior values.','changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','Plural-Forms':'nplurals=2; plural=(n != 1);','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:
 s=x['source_forms'];a=x['after_forms'];pl='one' in s;e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=s.get('one','') if pl else s.get('other',''),msgstr='' if pl else a.get('other',''),msgid_plural=s.get('other','') if pl else None,msgstr_plural={0:a.get('one',''),1:a.get('other','')} if pl else {})
 if '%' in str(s):e.flags.append('python-format')
 po.append(e)
po.save(str(root/'batch-1651-1700.sv.po'))
env={ln.split('=',1)[0]:ln.split('=',1)[1].strip().strip('"\'') for ln in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in ln and not ln.startswith('#')};s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com/resource_translations/'
for x in changes:
 u=base+x['translation_id'];g=s.get(u,timeout=60);g.raise_for_status();live=g.json()['data']['attributes'].get('strings') or {}
 if live!=x['before_forms']:raise RuntimeError(f"Snapshot conflict row {x['row']}: {live!r}")
read=[]
for x in changes:
 u=base+x['translation_id'];p=s.patch(u,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':x['after_forms'],'reviewed':True}}},timeout=60);p.raise_for_status();g=s.get(u,timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];got=a.get('strings') or {}
 if got!=x['after_forms'] or a.get('reviewed') is not True:raise RuntimeError(f"readback mismatch row {x['row']}")
 rows[x['row']-1]['target']=got;rows[x['row']-1]['reviewed_flag']=True;read.append({'row':x['row'],'translation_id':x['translation_id'],'before_forms':x['before_forms'],'after_forms':x['after_forms'],'readback_forms':got,'verified':True,'reviewed_status_readback_verified':True,'rationale':x['rationale']})
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(root/'line-review-1651-1700-readback.json').write_text(json.dumps({'project_id':'o:wildfire-games:p:0ad','rows_read_back':len(read),'patches_sent':len(read),'verified':len(read),'reviewed_status_verified':len(read),'changes':read},ensure_ascii=False,indent=2)+'\n');(root/'batch-1651-targets.txt').write_text('\n'.join(v for x in review for v in x['after_forms'].values())+'\n');print(json.dumps({'rows_reviewed':50,'changes':len(changes),'readback_verified':len(read)}))
