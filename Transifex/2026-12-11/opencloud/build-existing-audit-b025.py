import json,pathlib,polib
D=pathlib.Path(__file__).parent
rows=json.load(open(D/'existing-audit-b025-candidates.json',encoding='utf-8'))
fixes={
'Account disconnected or paused':('Kontot är frånkopplat eller pausat','”Disconnected” betyder frånkopplat, inte avstängt.'),
'Sync was successful, unresolved conflicts.':('Synkroniseringen lyckades, men olösta konflikter kvarstår.','Gör den motsägelsefulla statusraden till naturlig svenska.'),
'An old sync journal %1 was found, but could not be removed. Please make sure that no application is currently using it.':('En gammal synkroniseringsjournal %1 hittades, men kunde inte tas bort. Kontrollera att inget program använder den just nu.','”Program” är naturligare svensk benämning än ”applikation” här.'),
'The local folder »%1« already contains a folder used in a folder sync connection. Please pick another local folder!':('Den lokala mappen »%1« innehåller redan en mapp som ingår i en mappsynkronisering. Välj en annan lokal mapp!','Rättar den oidiomatiska ”mapp-synkroniseringsanslutningen”.'),
'The local folder »%1« is already contained in a folder used in a folder sync connection. Please pick another local folder!':('Den lokala mappen »%1« ligger redan i en mapp som ingår i en mappsynkronisering. Välj en annan lokal mapp!','Gör begränsningen tydlig och tar bort den oidiomatiska särskrivningen.'),
'The folder »%1« is used in a folder sync connection!':('Mappen »%1« används redan i en mappsynkronisering!','Rättar den onödigt långa formuleringen.'),
'No valid folder selected!':('Ingen giltig mapp har valts!','Naturligare svensk feltext.'),
'%1 of %2 used':('%1 av %2 används','Översätter ”of” och verbet i statusraden.'),
'Checking for changes in remote »%1«':('Kontrollerar ändringar i fjärrmappen »%1«','”Fjärrstyrningen” är fel betydelse; här avses fjärrmappen.'),
'Checking for changes in local »%1«':('Kontrollerar ändringar i den lokala mappen »%1«','Lägger till det underförstådda substantivet mapp.'),
'Reconciling changes':('Samordnar ändringar','Naturligare statusverb i synkroniseringssammanhang.'),
'This problem usually happens when the inotify watches are exhausted. Check the FAQ for details.':('Det här problemet uppstår vanligtvis när gränsen för antal inotify-bevakningar har nåtts. Se våra vanliga frågor för mer information.','Förklarar att systemets gräns för inotify-bevakningar är nådd.'),
'Select the Spaces root folder':('Välj arbetsytornas rotmapp','Harmoniserar Spaces med OpenCloud-termen arbetsyta.'),
'Connection Timeout':('Anslutningens tidsgräns','Översätter timeout till etablerad svensk term.'),
'No E-Tag received from server, check Proxy/Gateway':('Ingen ETag mottogs från servern; kontrollera proxyservern eller gatewayen','Använder standardstavningen ETag och översätter proxy/gateway.'),
'We received a different E-Tag for resuming. Retrying next time.':('Servern returnerade en annan ETag för återupptagningen. Försöker igen nästa gång.','Gör ETag-svaret och återupptagningen tydliga på svenska.'),
'We received an unexpected download Content-Length.':('Servern angav ett oväntat Content-Length-värde vid nedladdningen.','Återger Content-Length som HTTP-fält i stället för en nedladdad sträng.'),
'Server returned wrong content-range':('Servern returnerade ett felaktigt Content-Range-värde','Bevarar HTTP-fältnamnet och gör feltexten idiomatisk.'),
}
for r in rows:
 f=fixes.get(r['source'])
 if f:r['reviewed_target'],r['comment']=f;r['action']='corrected'
 else:r['reviewed_target']=r['previous_target'];r['comment']='Granskad rad för rad; översättningen är korrekt och passar sammanhanget.';r['action']='reviewed-unchanged'
assert len(rows)==40 and sum(r['action']=='corrected' for r in rows)==len(fixes),(len(rows),sum(r['action']=='corrected' for r in rows),len(fixes))
json.dump(rows,open(D/'existing-audit-b025-review.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
po=polib.POFile();po.metadata={'Project-Id-Version':'OpenCloud Desktop','PO-Revision-Date':'2026-12-11 00:00+0000','Last-Translator':'Swedish l10n review','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for r in rows:
 e=polib.POEntry(msgid=r['source'],msgstr=r['reviewed_target'],msgctxt=r['translation_id']);e.comment=r['comment'];e.tcomment='Transifex resource: '+r['resource']+'; key: '+str(r['key']);po.append(e)
po.save(str(D/'existing-audit-b025.sv.po'))
(D/'existing-audit-b025-targets.txt').write_text('\n'.join(r['reviewed_target'] for r in rows)+'\n',encoding='utf-8')
print('review rows',len(rows),'corrections',len(fixes))
