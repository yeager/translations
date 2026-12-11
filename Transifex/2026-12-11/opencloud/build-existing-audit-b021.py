import json,pathlib,polib
D=pathlib.Path(__file__).parent
rows=json.load(open(D/'existing-audit-b021-candidates.json',encoding='utf-8'))
fixes={
'Start with the main window visible, or if it is already running, bring it to the front. By default, the client launches in the background.':('Starta klienten med huvudfönstret synligt, eller visa fönstret om klienten redan körs. Som standard startar klienten i bakgrunden.','Gör det tydligt vad som ska startas respektive visas; originalet var oidiomatiskt.'),
'Write log to file (use - to write to stdout).':('Skriv loggen till en fil (använd - för att skriva till standardutdata).','Översätter standardutdata och gör instruktionen idiomatisk.'),
'Write each sync log output in a new file in folder.':('Skriv ut varje synkroniseringslogg i en ny fil i mappen.','”Synkroniseringsloggutdata” är en svårbegriplig sammansättning; den nya formuleringen beskriver åtgärden.'),
'Flush the log file after every write.':('Töm loggfilens buffert efter varje skrivning.','”Flush” avser här att tömma bufferten, inte att radera loggfilen.'),
'Forward all arguments to the cmd client. This argument must be the first.':('Vidarebefordra alla argument till cmd-klienten. Det här argumentet måste anges först.','”Anges först” är idiomatiskt för argumentordning.'),
'Could not remove folder':('Det gick inte att ta bort mappen','Naturlig svensk feltext.'),
'Folder Sync':('Mappsynkronisering','Rättar särskrivningen av det svenska sammansatta ordet.'),
'Account options Menu':('Menyn med kontoalternativ','Naturlig svensk benämning på menyn.'),
'Force sync now':('Tvinga fram synkronisering nu','”Tvinga fram” återger force naturligt i den här uppmaningen.'),
'Resume sync':('Återuppta synkroniseringen','Rättar felöversättningen ”CV” och återger resume.'),
'Pause sync':('Pausa synkroniseringen','Naturligare knapptext med bestämd form.'),
'Sync options menu':('Menyn med synkroniseringsalternativ','Naturligare svensk ordföljd.'),
}
for r in rows:
 f=fixes.get(r['source'])
 if f:r['reviewed_target'],r['comment']=f;r['action']='corrected'
 else:r['reviewed_target']=r['previous_target'];r['comment']='Granskad rad för rad; översättningen är korrekt och passar sammanhanget.';r['action']='reviewed-unchanged'
assert len(rows)==40 and sum(r['action']=='corrected' for r in rows)==len(fixes)
json.dump(rows,open(D/'existing-audit-b021-review.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
po=polib.POFile();po.metadata={'Project-Id-Version':'OpenCloud Desktop','PO-Revision-Date':'2026-12-11 00:00+0000','Last-Translator':'Swedish l10n review','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for r in rows:
 e=polib.POEntry(msgid=r['source'],msgstr=r['reviewed_target'],msgctxt=r['translation_id']);e.comment=r['comment'];e.tcomment='Transifex resource: '+r['resource']+'; key: '+str(r['key']);po.append(e)
po.save(str(D/'existing-audit-b021.sv.po'))
(D/'existing-audit-b021-targets.txt').write_text('\n'.join(r['reviewed_target'] for r in rows)+'\n',encoding='utf-8')
print('review rows',len(rows),'corrections',len(fixes))
