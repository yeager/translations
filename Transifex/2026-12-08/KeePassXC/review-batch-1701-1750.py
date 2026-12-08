import json,pathlib,requests,polib
B=pathlib.Path(__file__).parent
R={'develop':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--develop','stable-2.8':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--master'}
fix={
 ('PasswordWidget','Passwords match so far'):'Lösenorden stämmer hittills',
 ('PasswordWidget','Toggle Password (%1)'):'Visa/dölj lösenord (%1)',
 ('PasswordWidget','Toggle password visibility using Control + H. Open the password generator using Control + G.'):'Visa eller dölj lösenordet med Ctrl+H. Öppna lösenordsgeneratorn med Ctrl+G.',
 ('QObject','Cannot decrypt message'):'Det går inte att dekryptera meddelandet',
 ('QObject','Empty message received'):'Ett tomt meddelande togs emot',
 ('QObject','KeePassXC association failed, try again'):'Det gick inte att koppla till KeePassXC. Försök igen.',
}
token=next(x.split('=',1)[1].strip() for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session();h={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'};ledger=[]
for slug,rid in R.items():
 p=B/slug;rows=json.loads((p/'rows.json').read_text());ch=[]
 # Develop slice covers all 50; stable gets the same reviewed source/context set.
 if slug=='develop': selected=rows[1700:1750]
 else:
  keys={(x['context'],x['source']) for x in json.loads((B/'develop'/'rows.json').read_text())[1700:1750]}
  selected=[x for x in rows if (x['context'],x['source']) in keys]
 for x in selected:
  old=x['target'];v=fix.get((x['context'],x['source']),old)
  if v!=old:x['target']=v;x['target_batch_1701_1750_before']=old;ch.append(x)
  ledger.append({'resource':slug,'id':x['id'],'context':x['context'],'source':x['source'],'target':v,'decision':'retained after bilingual review' if v==old else 'corrected after bilingual review','changed':v!=old})
 (p/'rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 po=polib.POFile();po.metadata={'Project-Id-Version':'KeePassXC','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
 for x in rows:po.append(polib.POEntry(msgctxt=x['id'],msgid=x['source'],msgstr=x['target']))
 po.save(str(p/'keepassxc-reviewed.sv.po'));(p/'targets-final.txt').write_text('\n'.join(x['target'] for x in rows)+'\n')
 for i in range(0,len(ch),75):
  q=s.patch('https://rest.api.transifex.com/resource_translations',headers=h,json={'data':[{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}} for x in ch[i:i+75]]},timeout=90);q.raise_for_status()
 print(slug,'reviewed',len(selected),'rows; changed',len(ch))
ledger_path=B/'bilingual-review-ledger.json';prior=json.loads(ledger_path.read_text());prior.extend(ledger);ledger_path.write_text(json.dumps(prior,ensure_ascii=False,indent=2)+'\n')
