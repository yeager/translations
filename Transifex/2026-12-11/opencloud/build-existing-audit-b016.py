import json,pathlib,polib
D=pathlib.Path(__file__).parent
rows=json.load(open(D/'existing-audit-b016-candidates.json',encoding='utf-8'))
fixes={
'auth_forbidden':('Autentisering är inte tillåten','Översättningen beskriver nu korrekt att autentisering inte är tillåten.'),
'streaming_certificate_error':('Strömningen kan inte startas eftersom servercertifikatet inte är betrott. Filen hämtas automatiskt.','Formuleringen är idiomatisk svenska och bevarar innebörden.'),
'streaming_position_not_available':('”Positionen är inte tillgänglig”','Bestämd form ger en naturlig svensk formulering.'),
'share_warning_about_forwarding_public_links':('Alla som har länken har åtkomst till filen eller mappen.','Skråstrecket ersätts med tydlig svensk samordning.'),
'private_link_info':('Privat länk: endast personer som har åtkomst till filen eller mappen kan använda den. Använd den som en permanent länk för dig själv eller för att hänvisa andra till filer i delade mappar.','Tar bort snedstreck och den oidiomatiska formuleringen ”inom delningar”.'),
'download_notification_channel_description':('Visa filnamn och förlopp för nedladdningar.','Tydligare och mer idiomatisk kanalbeskrivning.'),
'upload_notification_channel_description':('Visa filnamn och förlopp för uppladdningar.','Tydligare och mer idiomatisk kanalbeskrivning.'),
'rate_dialog_title':('Betygsätt appen %1$s!','Källans appplatshållare saknades i översättningen.'),
'rate_dialog_description':('Om du gillar appen får du gärna ta en stund och betygsätta den. Din återkoppling betyder mycket för oss. ','Naturligare svenska; avslutande blanksteg bevaras.'),
}
for r in rows:
 f=fixes.get(r['key'])
 if f:r['reviewed_target'],r['comment']=f;r['action']='corrected'
 else:r['reviewed_target']=r['previous_target'];r['comment']='Granskad rad för rad; översättningen är korrekt och passar sammanhanget.';r['action']='reviewed-unchanged'
assert len(rows)==40 and sum(r['action']=='corrected' for r in rows)==9
json.dump(rows,open(D/'existing-audit-b016-review.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
po=polib.POFile();po.metadata={'Project-Id-Version':'OpenCloud Android','Report-Msgid-Bugs-To':'','POT-Creation-Date':'','PO-Revision-Date':'2026-12-11 00:00+0000','Last-Translator':'Swedish l10n review','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for r in rows:
 e=polib.POEntry(msgid=r['source'],msgstr=r['reviewed_target'],msgctxt=r['key']);e.comment=r['comment'];e.tcomment='Transifex resource: '+r['resource']+'; translation id: '+r['translation_id'];po.append(e)
po.save(str(D/'existing-audit-b016.sv.po'))
(D/'existing-audit-b016-targets.txt').write_text('\n'.join(r['reviewed_target'] for r in rows)+'\n',encoding='utf-8')
print('review rows',len(rows),'corrections',len(fixes))
