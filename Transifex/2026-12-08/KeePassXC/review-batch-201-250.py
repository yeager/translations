import json,pathlib,requests,polib
B=pathlib.Path(__file__).parent;R={'develop':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--develop','stable-2.8':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--master'}
fix={
 ('BinaryStream','String length exceeds 10 MiB limit (requested %1)'):'Stränglängden överskrider gränsen på 10 MiB (begärd längd: %1)',
 ('AutoTypeSelectDialog','Copy URL'):'Kopiera webbadress',
}
html_src='<p>The following shortcuts are available:<br/>\nCtrl+F - Focus search<br/>\nCtrl+1 - Type username<br/>\nCtrl+2 - Type password<br/>\nCtrl+3 - Type TOTP<br/>\nCtrl+4 - Type URL<br/>\nCtrl+5 - Use Virtual Keyboard (Windows Only)<br/>\nCtrl+Shift+1 - Copy username<br/>\nCtrl+Shift+2 - Copy password<br/>\nCtrl+Shift+3 - Copy TOTP<br/>\nCtrl+Shift+4 - Copy URL<br/>\n</p>'
html_tgt='<p>Följande genvägar finns tillgängliga:<br/>\nCtrl+F - Gå till sökfältet<br/>\nCtrl+1 - Skriv användarnamn<br/>\nCtrl+2 - Skriv lösenord<br/>\nCtrl+3 - Skriv TOTP<br/>\nCtrl+4 - Skriv webbadress<br/>\nCtrl+5 - Använd virtuellt tangentbord (endast Windows)<br/>\nCtrl+Skift+1 - Kopiera användarnamn<br/>\nCtrl+Skift+2 - Kopiera lösenord<br/>\nCtrl+Skift+3 - Kopiera TOTP<br/>\nCtrl+Skift+4 - Kopiera webbadress<br/>\n</p>'
fix[('AutoTypeSelectDialog',html_src)]=html_tgt
fix[('BrowserEntrySaveDialog','KeePassXC - Select Database')]='KeePassXC – välj databas'
token=next(x.split('=',1)[1].strip() for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();h={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'};ledger=[]
for slug,rid in R.items():
 p=B/slug;rows=json.loads((p/'rows.json').read_text());ch=[]
 for n,x in enumerate(rows[200:250],201):
  old=x['target'];v=fix.get((x['context'],x['source']),old)
  if v!=old:x['target']=v;x['target_batch_201_250_before']=old;ch.append(x)
  ledger.append({'row':n,'resource':slug,'id':x['id'],'context':x['context'],'source':x['source'],'target':v,'decision':'retained after bilingual review' if v==old else 'corrected after bilingual review','changed':v!=old})
 (p/'rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');po=polib.POFile();po.metadata={'Project-Id-Version':'KeePassXC','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
 for x in rows:po.append(polib.POEntry(msgctxt=x['id'],msgid=x['source'],msgstr=x['target']))
 po.save(str(p/'keepassxc-reviewed.sv.po'));(p/'targets-final.txt').write_text('\n'.join(x['target'] for x in rows)+'\n')
 for i in range(0,len(ch),75):
  q=s.patch('https://rest.api.transifex.com/resource_translations',headers=h,json={'data':[{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}} for x in ch[i:i+75]]},timeout=90);q.raise_for_status()
 print(slug,'reviewed',50,'rows, changed',len(ch))
path=B/'bilingual-review-ledger.json';prior=json.loads(path.read_text());prior.extend(ledger);path.write_text(json.dumps(prior,ensure_ascii=False,indent=2)+'\n')
