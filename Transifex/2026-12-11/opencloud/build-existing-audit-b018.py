import json,pathlib,polib
D=pathlib.Path(__file__).parent
rows=json.load(open(D/'existing-audit-b018-candidates.json',encoding='utf-8'))
fixes={
'release_notes_bugfixes_title':('Mindre felkorrigeringar','”Felkorrigeringar” är naturligare svensk rubrik för mindre programfel.'),
'release_notes_4_5_0_title_feedback_in_previews':('Återkoppling när statusen ”Tillgänglig offline” ändras i alla förhandsvisningar','Gör det tydligt att användaren ändrar filens offline-status.'),
'release_notes_4_5_0_subtitle_feedback_in_previews':('Återkoppling har lagts till när statusen ”Tillgänglig offline” ändras i alla förhandsvisningar, och alternativmenyn har uppdaterats utifrån filens status','Tydliggör vilken status som ändras och gör satsen idiomatisk.'),
'release_notes_4_5_0_title_light_users':('Begränsade användare','OpenClouds dokumentation beskriver User Light som en roll med begränsad systembehörighet.'),
'release_notes_4_5_0_subtitle_quota_improvements':('Lagringsanvändningen uppdateras ofta vid fil- och uppdateringsåtgärder och visas i kontohanteraren och sidomenyn','”Sidomenyn” är den etablerade svenska benämningen här; ”lådmenyn” är en direktöversättning.'),
'release_notes_4_5_1_subtitle_strange_behaviour_apps_provider':('Filer öppnas nu korrekt när de skapas av appar','”Applikationsleverantörer” syftar felaktigt på leverantörer snarare än appar.'),
'password_policy_min_characters':('Minst %1$d tecken','Kortare och naturligare svenska; mängden följer av ”minst”.'),
'password_policy_max_characters':('Högst %1$d tecken','Kortare och naturligare svenska; mängden följer av ”högst”.'),
}
for r in rows:
 f=fixes.get(r['key'])
 if f:r['reviewed_target'],r['comment']=f;r['action']='corrected'
 else:r['reviewed_target']=r['previous_target'];r['comment']='Granskad rad för rad; översättningen är korrekt och passar sammanhanget.';r['action']='reviewed-unchanged'
assert len(rows)==40 and sum(r['action']=='corrected' for r in rows)==len(fixes)
json.dump(rows,open(D/'existing-audit-b018-review.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
po=polib.POFile();po.metadata={'Project-Id-Version':'OpenCloud Android','PO-Revision-Date':'2026-12-11 00:00+0000','Last-Translator':'Swedish l10n review','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for r in rows:
 e=polib.POEntry(msgid=r['source'],msgstr=r['reviewed_target'],msgctxt=r['key']);e.comment=r['comment'];e.tcomment='Transifex resource: '+r['resource']+'; translation id: '+r['translation_id'];po.append(e)
po.save(str(D/'existing-audit-b018.sv.po'))
(D/'existing-audit-b018-targets.txt').write_text('\n'.join(r['reviewed_target'] for r in rows)+'\n',encoding='utf-8')
print('review rows',len(rows),'corrections',len(fixes))
