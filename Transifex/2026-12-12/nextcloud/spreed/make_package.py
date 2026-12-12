import json
from pathlib import Path
from xml.etree.ElementTree import Element,SubElement,ElementTree
D=Path(__file__).parent;rows=json.loads((D/'spreed-source.json').read_text())
tr={
'Too many uploads, please try again later':{'other':'För många uppladdningar – försök igen senare'},
'Uploading files is not allowed in this conversation':{'other':'Det är inte tillåtet att ladda upp filer i den här konversationen'},
'Upload by %s':{'other':'Uppladdat av %s'},
'The `external_call_service_public_key` configuration is not a valid PEM encoded ECDSA P-384 public key. Requests from the external call service can not be verified.':{'other':'Konfigurationen `external_call_service_public_key` innehåller inte en giltig PEM-kodad ECDSA-publik nyckel av typen P-384. Anrop från den externa samtalstjänsten kan inte verifieras.'},
'Folder: {path}':{'other':'Mapp: {path}'},
'Uploading to shared folder of {owner}':{'other':'Laddar upp till den delade mappen för {owner}'},
'Guests and participants without storage can upload files':{'other':'Gäster och deltagare utan lagringsutrymme kan ladda upp filer'},
'Only participants with storage can upload files':{'other':'Endast deltagare med lagringsutrymme kan ladda upp filer'},
'Guests can now upload files.':{'other':'Gäster kan nu ladda upp filer.'},
'File uploads have been limited to participants with storage.':{'other':'Filuppladdning är nu begränsad till deltagare med lagringsutrymme.'},
'Could not change file uploads for guests':{'other':'Det gick inte att ändra filuppladdning för gäster'},
'Allow file uploads from guests and participants without storage':{'other':'Tillåt gäster och deltagare utan lagringsutrymme att ladda upp filer'},
'File uploads':{'other':'Filuppladdningar'},
'Notifications paused':{'other':'Aviseringar pausade'},
'Notifications off':{'other':'Aviseringar avstängda'},
'Too many searches, try again in a moment':{'other':'För många sökningar – försök igen om en stund'},
'Start chat':{'other':'Starta konversation'},
'%n room:%n rooms':{'one':'%n rum','other':'%n rum'},
'{shown} of about %n room:{shown} of about %n rooms':{'one':'{shown} av ungefär %n rum','other':'{shown} av ungefär %n rum'},
'%n room shown, scroll for more:%n rooms shown, scroll for more':{'one':'%n rum visas, rulla för att se fler','other':'%n rum visas, rulla för att se fler'},
'Search by name or enter @alice:example.org':{'other':'Sök på namn eller ange @alice:example.org'},
'Your homeserver decides which users you can find. A full Matrix user ID always works.':{'other':'Din hemserver avgör vilka användare du kan hitta. Ett fullständigt Matrix-användar-ID fungerar alltid.'},
'More users match, type more of the name':{'other':'Fler användare matchar. Skriv mer av namnet'},
'Search rooms or enter a room address':{'other':'Sök efter rum eller ange en rumsadress'},
'Invite only':{'other':'Endast inbjudna'},
'Show more rooms':{'other':'Visa fler rum'},
'No rooms found. The room directory only lists rooms that are published in it, rooms you are invited to appear in the conversation list.':{'other':'Inga rum hittades. Rumskatalogen visar bara rum som har publicerats där. Rum som du har bjudits in till visas i konversationslistan.'},
'This will notify all participants.':{'other':'Alla deltagare får en avisering.'},
'This will notify %n participant.:This will notify %n participants.':{'one':'En avisering skickas till %n deltagare.','other':'En avisering skickas till %n deltagare.'},
'Hosted on {server}':{'other':'Driftas på {server}'},
'Matrix room on {server}':{'other':'Matrix-rum på {server}'},
'Guests can join via link':{'other':'Gäster kan ansluta via länk'},
'The login belongs to a Matrix user of another homeserver or to a different Matrix account':{'other':'Inloggningen tillhör en Matrix-användare på en annan hemserver eller ett annat Matrix-konto'},
'The homeserver did not accept the login, try again':{'other':'Hemservern godkände inte inloggningen. Försök igen'},
'The login could not be matched to this session, try again':{'other':'Inloggningen kunde inte kopplas till den här sessionen. Försök igen'},
'The login took too long, try again':{'other':'Inloggningen tog för lång tid. Försök igen'},
'The login was cancelled':{'other':'Inloggningen avbröts'},
'The homeserver does not offer single sign-on':{'other':'Hemservern erbjuder inte enkel inloggning'},
'No Matrix account is linked':{'other':'Inget Matrix-konto är länkat'},
'The homeserver received too many login attempts, try again in %n minute:The homeserver received too many login attempts, try again in %n minutes':{'one':'Hemservern har tagit emot för många inloggningsförsök. Försök igen om %n minut','other':'Hemservern har tagit emot för många inloggningsförsök. Försök igen om %n minuter'},
'The homeserver received too many login attempts, try again later':{'other':'Hemservern har tagit emot för många inloggningsförsök. Försök igen senare'},
'You log in at your homeserver. This client appears as a new device on your Matrix account.':{'other':'Du loggar in på din hemserver. Den här klienten visas som en ny enhet på ditt Matrix-konto.'},
'Logged in to Matrix':{'other':'Inloggad på Matrix'},
'Could not log in to Matrix':{'other':'Det gick inte att logga in på Matrix'},
'Log in with single sign-on':{'other':'Logga in med enkel inloggning'},
'Log in with {name}':{'other':'Logga in med {name}'},
'The homeserver ended the session of this client. Log in again to continue.':{'other':'Hemservern avslutade sessionen för den här klienten. Logga in igen för att fortsätta.'},
'Start audio-only recording':{'other':'Starta ljudinspelning'},
'You are not allowed to upload files in this conversation':{'other':'Du får inte ladda upp filer i den här konversationen'},
'The `external_call_service_public_key` configuration is not a valid PEM encoded ECDSA P-256 or P-384 public key. Requests from the external call service can not be verified.':{'other':'Konfigurationen `external_call_service_public_key` innehåller inte en giltig PEM-kodad ECDSA-publik nyckel av typen P-256 eller P-384. Anrop från den externa samtalstjänsten kan inte verifieras.'},
}
assert len(rows)==len(tr)==50 and {x['source'] for x in rows}==set(tr), (len(rows),set(x['source'] for x in rows)^set(tr))
targets=[]
for x in rows:
 forms=tr[x['source']];assert x['pluralized']==('one' in forms),(x['source'],x['pluralized'],forms);assert set(forms)==set(x['source_forms']),(x['source'],x['source_forms'],forms)
 targets.append({'id':x['id'],'key_id':x['key_id'],'source':x['source'],'pluralized':x['pluralized'],'source_forms':x['source_forms'],'target':forms})
(D/'spreed-targets.json').write_text(json.dumps(targets,ensure_ascii=False,indent=2)+'\n')
def q(s):return json.dumps(s,ensure_ascii=False)
po=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Talk\\n"','"Last-Translator: Jonatan Nyberg\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"PO-Revision-Date: 2026-12-12 00:00+0000\\n"','"Language: sv\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','']
for x in targets:
 po += [f'msgctxt {q("Transifex ID: "+x["id"])}']
 if x['pluralized']:po += [f'msgid {q(x["source_forms"]["one"])}',f'msgid_plural {q(x["source_forms"]["other"])}',f'msgstr[0] {q(x["target"]["one"])}',f'msgstr[1] {q(x["target"]["other"])}','']
 else:po += [f'msgid {q(x["source_forms"]["other"])}',f'msgstr {q(x["target"]["other"])}','']
(D/'spreed-reviewed-2026-12-12.sv.po').write_text('\n'.join(po))
tmx=Element('tmx',version='1.4');SubElement(tmx,'header',{'creationtool':'translation-review','creationtoolversion':'1','segtype':'sentence','o-tmf':'unknown','adminlang':'en','srclang':'en','datatype':'PlainText'});body=SubElement(tmx,'body')
for x in targets:
 for form in (('one','other') if x['pluralized'] else ('other',)):
  tu=SubElement(body,'tu',{'tuid':x['id']+':'+form});a=SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'en'});SubElement(a,'seg').text=x['source_forms'][form];b=SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'sv'});SubElement(b,'seg').text=x['target'][form]
ElementTree(tmx).write(D/'spreed-reviewed-2026-12-12.tmx',encoding='utf-8',xml_declaration=True)
(D/'spreed-targets.txt').write_text('\n'.join(x['id'] for x in targets)+'\n');print('Prepared',len(targets),'source strings,',sum(len(x['target']) for x in targets),'forms')
