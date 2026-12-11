import json,pathlib,polib
D=pathlib.Path(__file__).parent
rows=json.load(open(D/'existing-audit-b022-candidates.json',encoding='utf-8'))
fixes={
'Syncing %1':('Synkroniserar %1','Gör statusmeddelandet till en naturlig svensk verbfras.'),
'%5 left, %1 of %2, file %3 of %4':('%5 kvar, %1 av %2, fil %3 av %4','Översätter alla förekomster av ”of” och bevarar ordningen på platshållarna.'),
'%1 of %2, file %3 of %4':('%1 av %2, fil %3 av %4','Översätter ”of” och bevarar ordningen på platshållarna.'),
'file %1 of %2':('fil %1 av %2','Översätter ”of”.'),
'Select a local folder to synchronize your Spaces to:':('Välj en lokal mapp för synkronisering av dina arbetsytor:','Harmoniserar Spaces med OpenCloud-termen arbetsytor.'),
'Enter the path to the Spaces root folder. This folder will contain all your synchronized Spaces.':('Ange sökvägen till arbetsytornas rotmapp. Här sparas alla dina synkroniserade arbetsytor.','Harmoniserar Spaces och ersätter den oidiomatiska ”Spaces-rotmappen”.'),
'Click to select the Spaces root folder.':('Klicka för att välja arbetsytornas rotmapp.','Harmoniserar Spaces och gör genitivformen naturlig.'),
'Select a remote destination folder':('Välj en målmapp på servern','”Målmapp på servern” är tydligare och naturligare än ”fjärrdestinationsmapp”.'),
'&Update Channel':('&Uppdateringskanal','Etiketten är ett menynamn, inte en uppmaning att uppdatera kanalen.'),
'<html>The update channel determines which client updates will be offered for installation.<ul><li>"stable" contains only upgrades that are considered reliable</li></ul><br>⚠️Downgrades are not supported. If you switch to a stable channel this change will only be applied with the next major release.</html>':'<html>Uppdateringskanalen avgör vilka klientuppdateringar som erbjuds för installation.<ul><li>”stable” innehåller endast uppgraderingar som anses tillförlitliga</li></ul><br>⚠️Nedgraderingar stöds inte. Om du byter till en stabil kanal tillämpas ändringen först i nästa huvudversion.</html>',
'Login failed, please try it again':('Inloggningen misslyckades – försök igen','Delar upp den engelska kommateckenmeningen i två naturliga svenska meningar.'),
'Connection timed out':('Anslutningen tog för lång tid','Naturligare feltext än en direktöversättning av ”timed out”.'),
'Unknown error: network reply was deleted':('Okänt fel: nätverkssvaret togs bort','Rättar genusfelet och använder naturlig svensk ordföljd.'),
}
for r in rows:
 f=fixes.get(r['source'])
 if f:
  if isinstance(f,tuple):r['reviewed_target'],r['comment']=f
  else:r['reviewed_target']=f;r['comment']='Bevarar den bokstavliga kanalidentifieraren ”stable” och översätter omgivande text.'
  r['action']='corrected'
 else:r['reviewed_target']=r['previous_target'];r['comment']='Granskad rad för rad; översättningen är korrekt och passar sammanhanget.';r['action']='reviewed-unchanged'
assert len(rows)==40 and sum(r['action']=='corrected' for r in rows)==len(fixes)
json.dump(rows,open(D/'existing-audit-b022-review.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
po=polib.POFile();po.metadata={'Project-Id-Version':'OpenCloud Desktop','PO-Revision-Date':'2026-12-11 00:00+0000','Last-Translator':'Swedish l10n review','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for r in rows:
 e=polib.POEntry(msgid=r['source'],msgstr=r['reviewed_target'],msgctxt=r['translation_id']);e.comment=r['comment'];e.tcomment='Transifex resource: '+r['resource']+'; key: '+str(r['key']);po.append(e)
po.save(str(D/'existing-audit-b022.sv.po'))
(D/'existing-audit-b022-targets.txt').write_text('\n'.join(r['reviewed_target'] for r in rows)+'\n',encoding='utf-8')
print('review rows',len(rows),'corrections',len(fixes))
