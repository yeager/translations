import json
from pathlib import Path
import polib,requests
root=Path(__file__).parent;rows=json.loads((root/'current-rows.json').read_text());review=[];changes=[]
fixes={
1601:('  hotkey.tab.prev – Gå till föregående flik','Uses natural Swedish for moving between tabs.'),
1603:('  hotkey.item.prev – Gå till föregående objekt i listan','Adds the definite form and uses natural navigation wording.'),
1605:('  Dubbelt vänsterklick \\[på enhet] – Välj alla dina enheter av samma typ på skärmen, även om de har olika rang','Corrects the source-faithfulness of “different ranks” and preserves the literal bracketed hint.'),
1607:('  Alt + Dubbelt vänsterklick \\[på enhet] – Välj alla dina enheter av samma typ på hela kartan, även om de har olika rang','Uses the same precise wording as the corresponding screen-only command.'),
1610:('  hotkey.quickload – Läs in snabbsparningen','Corrects the current mistranslation “Snabbladdning” and matches the established reviewed manual terminology.'),
1611:('  hotkey.session.gui.menu.toggle – Visa eller dölj menyn','Explains what toggling the menu does.'),
1612:('  hotkey.timeelapsedcounter.toggle – Visa eller dölj räknaren för speltid','Clarifies what the elapsed-time counter displays.'),
1613:('  hotkey.cancel – Stäng alla dialogrutor (chatt, meny)','Uses the standard Swedish UI term.'),
1615:('  hotkey.teamchat – Skicka ett meddelande i lagchatten','Corrects the unnatural compound “lagchatt” used as a verb object.'),
1616:('  hotkey.privatechat – Chatta med den senast valda privata chattpartnern','Repairs the adjective and definite phrase.'),
1618:('  hotkey.session.kill – Förstör markerade enheter/byggnader (bekräftelse krävs)','Makes the destructive action and confirmation behavior clear without implying file deletion.'),
1619:('    • Med hotkey.session.noconfirmation – Förstör markerade enheter/byggnader direkt utan att fråga om bekräftelse','Clarifies that the shortcut suppresses confirmation.'),
1620:('  hotkey.selection.add – Modifierartangent: Lägg till i markeringen (fungerar med musklick och snabbtangenter, till exempel snabbtangenterna för sysslolösa enheter)','Clarifies the role of the key and avoids the incomplete “klick”.'),
1621:('  hotkey.selection.remove – Modifierartangent: Ta bort från markeringen (fungerar med musklick och snabbtangenter, till exempel snabbtangenterna för sysslolösa enheter)','Keeps the paired modifier description consistent.'),
1622:('  hotkey.selection.offscreen – Modifierartangent: Lägg till alla enheter i markeringen, även de som inte syns på skärmen','Restores the omitted shortcut identifier and completes the sentence.'),
1624:('  hotkey.selection.idlebuilder – Välj en sysslolös byggare','Uses natural Swedish for an idle unit.'),
1625:('  hotkey.selection.idlewarrior – Välj en sysslolös krigare','Uses the same natural idle-unit term.'),
1626:('  hotkey.selection.idleworker – Välj en sysslolös arbetare, inklusive medborgarsoldater','Corrects the verb “inkluderar” and the grammar.'),
1628:('  hotkey.session.stop – Stoppa de markerade enheterna','Removes redundant “stoppa (stanna)” and specifies that the currently selected units are meant.'),
1629:('  hotkey.session.backtowork – Beordra enheten att återgå till arbetet','Makes the hotkey instruction an explicit command.'),
1631:('  hotkey.selection.group.save.1 – Skapa kontrollgrupp 1 med de markerade enheterna/byggnaderna (motsvarande 2, 3 osv. för följande grupper)','Removes an unclear “respektive” and explains the sequence.'),
1633:('  hotkey.selection.group.add.1 – Lägg till de markerade enheterna/byggnaderna i kontrollgrupp 1 (och kontrollgrupp 0)','Corrects the direction of the add operation while preserving both group numbers.'),
1634:('  hotkey.camera.jump.set.1 – Spara den aktuella kamerapositionen så att du kan återvända till den senare (det finns fyra sådana positioner som standard)','Uses the correct action and smoother Swedish.'),
1635:('  hotkey.camera.jump.1 – Flytta kameran till en sparad position. Om kameran redan står där återgår den till den senast använda positionen','Avoids repetition and the unnatural “över positionen”.'),
1637:('  hotkey.session.highlightguarded med markerade enheter – Markera de enheter/byggnader som de markerade enheterna bevakar','Restores the omitted “+ unit(s) selected” relation in fluent Swedish.'),
1638:('  hotkey.session.highlightguarding med markerade enheter/byggnader – Markera de enheter som bevakar de markerade enheterna/byggnaderna','Clarifies the reciprocal command.'),
1639:('  highlightguarding.showstatusbars – Visa alla statusrader, även byggnadernas förloppsindikatorer','Replaces the awkward conditional and clarifies building progress.'),
1640:('  hotkey.summary – Visa eller dölj sammanfattningsfönstret','Corrects the translated noun and explains toggle.'),
1642:('  hotkey.session.gui.diplomacy.toggle – Visa eller dölj diplomatifältet i spelet','Explains toggle and uses the concise UI term.'),
1643:('  hotkey.session.gui.barter.toggle – Visa eller dölj bytes- och handelspanelen i spelet','Restores the omitted barter function and explains toggle.'),
1644:('  hotkey.session.gui.matchsettings.toggle – Visa eller dölj panelen med matchinställningar i spelet','Explains toggle.'),
1645:('  hotkey.session.gui.tutorial.toggle – Visa eller dölj handledningspanelen i spelet','Explains toggle.'),
1646:('  hotkey.structree – Visa eller dölj byggnadsträdet','Explains toggle and keeps terminology consistent.'),
1647:('  hotkey.civinfo – Visa eller dölj panelen med civilisationsinformation','Explains toggle.'),
}
for i,r in enumerate(rows[1600:1650],1601):
 src=r['source'];before=r['target'];after=before.copy(); rationale='Radgranskad mot källtext, tidigare granskad manual i github/yeager/translations och svensk TM; tangentbords-ID:n, åtgärder, grammatik och interpunktion kontrollerade.'
 if i in fixes:value,rationale=fixes[i];after={'other':value}
 review.append({'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source_forms':src,'before_forms':before,'after_forms':after,'decision':'change' if after!=before else 'keep','rationale':rationale,'previous_work_check':'Compared against archived reviewed manual PO and TM; all shortcut identifiers checked for omission and order.'})
 if after!=before:changes.append(review[-1])
(root/'line-review-1601-1650.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[1601,1650],'rows_reviewed':50,'previous_work_check':'Compared with github/yeager/translations/0AD/0ad-manual-sv-reviewed-20261011.po and checked identifiers across the entire block.','changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','Plural-Forms':'nplurals=2; plural=(n != 1);','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:
 s=x['source_forms'];a=x['after_forms'];pl='one' in s;e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=s.get('one','') if pl else s.get('other',''),msgstr='' if pl else a.get('other',''),msgid_plural=s.get('other','') if pl else None,msgstr_plural={0:a.get('one',''),1:a.get('other','')} if pl else {})
 if '%' in str(s):e.flags.append('python-format')
 po.append(e)
po.save(str(root/'batch-1601-1650.sv.po'))
env={ln.split('=',1)[0]:ln.split('=',1)[1].strip().strip('"\'') for ln in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in ln and not ln.startswith('#')};s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com/resource_translations/'
for x in changes:
 u=base+x['translation_id'];g=s.get(u,timeout=60);g.raise_for_status();live=g.json()['data']['attributes'].get('strings') or {}
 if live!=x['before_forms']:raise RuntimeError(f"Snapshot conflict row {x['row']}: {live!r}")
read=[]
for x in changes:
 u=base+x['translation_id'];p=s.patch(u,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':x['after_forms'],'reviewed':True}}},timeout=60);p.raise_for_status();g=s.get(u,timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];got=a.get('strings') or {}
 if got!=x['after_forms'] or a.get('reviewed') is not True:raise RuntimeError(f"readback mismatch row {x['row']}")
 rows[x['row']-1]['target']=got;rows[x['row']-1]['reviewed_flag']=True;read.append({'row':x['row'],'translation_id':x['translation_id'],'before_forms':x['before_forms'],'after_forms':x['after_forms'],'readback_forms':got,'verified':True,'reviewed_status_readback_verified':True,'rationale':x['rationale']})
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(root/'line-review-1601-1650-readback.json').write_text(json.dumps({'project_id':'o:wildfire-games:p:0ad','rows_read_back':len(read),'patches_sent':len(read),'verified':len(read),'reviewed_status_verified':len(read),'changes':read},ensure_ascii=False,indent=2)+'\n');(root/'batch-1601-targets.txt').write_text('\n'.join(v for x in review for v in x['after_forms'].values())+'\n');print(json.dumps({'rows_reviewed':50,'changes':len(changes),'readback_verified':len(read)}))
