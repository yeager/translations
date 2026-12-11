import json,pathlib,polib
D=pathlib.Path(__file__).parent
rows=json.load(open(D/'existing-audit-b023-candidates.json',encoding='utf-8'))
fixes={
'Preparing the account':('Förbereder kontot','Ger statusraden en naturlig svensk presensform.'),
'Sync connections':('Synkroniseringsanslutningar','Översätter rubriken i stället för att göra den till en uppmaning.'),
'Confirm removal of Space':('Bekräfta borttagning av arbetsyta','Harmoniserar Space med OpenCloud-termen arbetsyta.'),
'Sync Running':('Synkronisering pågår','Rättar den felaktiga formuleringen ”Synkronisera körning”.'),
'Sync paused by user':('Synkroniseringen har pausats av användaren','Naturlig svensk statusform.'),
'Internet connection is metered':('Internetanslutningen har datatak','Metered connection betyder att anslutningen har datatak eller datadebitering, inte att den är mätbar.'),
'Synchronization is paused because the Internet connection is a metered connection<p>Do you really want to force a Synchronization now?':('Synkroniseringen har pausats eftersom internetanslutningen har datatak.<p>Vill du verkligen tvinga fram synkronisering nu?','Förtydligar datataket och harmoniserar force sync med tidigare strängar.'),
'User triggered force sync':('Tvångssynkronisering på användarens begäran','Naturligare svensk statusbeskrivning.'),
'Mark as read':('Markera som läst','Översättningen lade felaktigt till ”alla”.'),
'Captive portal prevents connections to the server.':('En inloggningsportal blockerar anslutningen till servern.','Översätter captive portal med en begriplig svensk nätverksterm.'),
'Sync is paused due to metered internet connection':('Synkroniseringen är pausad eftersom internetanslutningen har datatak','Harmoniserar metered connection med motsvarande inställningstext.'),
'Not Synced':('Inte synkroniserad','Återger not synced tydligare än ”ur synk”.'),
'An update is available for this AppImage of %1. Do you want to install this update?\n\nThe update will be performed in the background, and overwrite the current AppImage file. You need to restart the app to complete the update.':('Det finns en uppdatering för den här AppImage-versionen av %1. Vill du installera den?\n\nUppdateringen genomförs i bakgrunden och skriver över den aktuella AppImage-filen. Du måste starta om appen för att slutföra uppdateringen.','Gör AppImage-formuleringen idiomatisk och tar bort den onödiga upprepningen av ”uppdatering”.'),
'Unsupported Server Version':('Serverversionen stöds inte','Naturligare svensk rubrik.'),
'Application is shutting down':('Programmet avslutas','Idiomatisk svensk systemstatus.'),
'The Virtual filesystem feature does not support a drive as sync root':('I det virtuella filsystemet kan du inte använda en enhet som rotmapp för synkronisering','Gör begränsningen tydligare och mer idiomatisk.'),
}
for r in rows:
 f=fixes.get(r['source'])
 if f:r['reviewed_target'],r['comment']=f;r['action']='corrected'
 else:r['reviewed_target']=r['previous_target'];r['comment']='Granskad rad för rad; översättningen är korrekt och passar sammanhanget.';r['action']='reviewed-unchanged'
assert len(rows)==40 and sum(r['action']=='corrected' for r in rows)==len(fixes)
json.dump(rows,open(D/'existing-audit-b023-review.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
po=polib.POFile();po.metadata={'Project-Id-Version':'OpenCloud Desktop','PO-Revision-Date':'2026-12-11 00:00+0000','Last-Translator':'Swedish l10n review','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for r in rows:
 e=polib.POEntry(msgid=r['source'],msgstr=r['reviewed_target'],msgctxt=r['translation_id']);e.comment=r['comment'];e.tcomment='Transifex resource: '+r['resource']+'; key: '+str(r['key']);po.append(e)
po.save(str(D/'existing-audit-b023.sv.po'))
(D/'existing-audit-b023-targets.txt').write_text('\n'.join(r['reviewed_target'] for r in rows)+'\n',encoding='utf-8')
print('review rows',len(rows),'corrections',len(fixes))
