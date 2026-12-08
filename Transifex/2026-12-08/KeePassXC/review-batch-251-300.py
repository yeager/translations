import json,pathlib,requests,polib
B=pathlib.Path(__file__).parent;R={'develop':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--develop','stable-2.8':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--master'}
fix={
 ('BrowserPasskeysConfirmationDialog','KeePassXC - Passkey credentials'):'KeePassXC – uppgifter för passnycklar',
 ('BrowserPasskeysConfirmationDialog','Do you want to register a passkey for:'):'Vill du registrera en passnyckel för:',
 ('BrowserService','A request for creating a new group "%1" has been received.\nDo you want to create this group?\n'):'En begäran om att skapa en ny grupp "%1" har tagits emot.\nVill du skapa den här gruppen?\n',
 ('BrowserService','You have received an association request for the following database:\n%1\n\nGive the connection a unique name or ID, for example:\nchrome-laptop.'):'Du har fått en begäran om att koppla följande databas:\n%1\n\nGe anslutningen ett unikt namn eller ID, till exempel:\nchrome-laptop.',
 ('BrowserService','Do you want to update the information in %1 - %2?'):'Vill du uppdatera informationen i %1 – %2?',
 ('BrowserService','KeePassXC - Create a new group'):'KeePassXC – skapa en ny grupp',
 ('BrowserService','KeePassXC - Overwrite existing key?'):'KeePassXC – vill du skriva över den befintliga nyckeln?',
 ('BrowserService','KeePassXC - Update Entry'):'KeePassXC – uppdatera post',
 ('BrowserService','KeePassXC - Delete entry'):'KeePassXC – ta bort post',
 ('BrowserService','KeePassXC - New key association request'):'KeePassXC – ny begäran om nyckelkoppling',
 ('BrowserService','KeePassXC - Passkey credentials'):'KeePassXC – uppgifter för passnycklar',
 ('BrowserService','Register a new passkey to this entry:'):'Registrera en ny passnyckel för den här posten:',
 ('BrowserSettingsWidget','This is required for accessing your databases with KeePassXC-Browser'):'Det här krävs för att komma åt dina databaser med KeePassXC-Browser',
 ('BrowserSettingsWidget','Request to unlock the database if it is locked'):'Begär att databasen låses upp om den är låst',
 ('BrowserSettingsWidget','Match URL scheme (e.g., https://example.com)'):'Matcha webbadressens schema (t.ex. https://example.com)',
}
token=next(x.split('=',1)[1].strip() for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();h={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'};ledger=[]
for slug,rid in R.items():
 p=B/slug;rows=json.loads((p/'rows.json').read_text());ch=[]
 for n,x in enumerate(rows[250:300],251):
  old=x['target'];v=fix.get((x['context'],x['source']),old)
  if v!=old:x['target']=v;x['target_batch_251_300_before']=old;ch.append(x)
  ledger.append({'row':n,'resource':slug,'id':x['id'],'context':x['context'],'source':x['source'],'target':v,'decision':'retained after bilingual review' if v==old else 'corrected after bilingual review','changed':v!=old})
 (p/'rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');po=polib.POFile();po.metadata={'Project-Id-Version':'KeePassXC','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
 for x in rows:po.append(polib.POEntry(msgctxt=x['id'],msgid=x['source'],msgstr=x['target']))
 po.save(str(p/'keepassxc-reviewed.sv.po'));(p/'targets-final.txt').write_text('\n'.join(x['target'] for x in rows)+'\n')
 for i in range(0,len(ch),75):
  q=s.patch('https://rest.api.transifex.com/resource_translations',headers=h,json={'data':[{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}} for x in ch[i:i+75]]},timeout=90);q.raise_for_status()
 print(slug,'reviewed',50,'rows, changed',len(ch))
path=B/'bilingual-review-ledger.json';prior=json.loads(path.read_text());prior.extend(ledger);path.write_text(json.dumps(prior,ensure_ascii=False,indent=2)+'\n')
