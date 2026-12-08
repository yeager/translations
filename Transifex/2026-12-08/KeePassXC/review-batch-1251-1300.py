import json,pathlib,requests,polib
B=pathlib.Path(__file__).parent;R={'develop':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--develop','stable-2.8':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--master'}
fix={
 ('KeePass1Reader',"Read group field data doesn't match size"):'Inlästa data för gruppfältet stämmer inte med fältets storlek',
 ('KeePass1Reader','Incorrect group creation time field size'):'Felaktig storlek på fältet för gruppens skapandetid',
 ('KeePass1Reader','Incorrect group modification time field size'):'Felaktig storlek på fältet för gruppens ändringstid',
 ('KeePass1Reader','Incorrect group access time field size'):'Felaktig storlek på fältet för gruppens åtkomsttid',
 ('KeePass1Reader','Incorrect group expiry time field size'):'Felaktig storlek på fältet för gruppens förfallotid',
 ('KeePass1Reader','Invalid entry field size'):'Ogiltig fältstorlek för posten',
 ('KeePass1Reader',"Read entry field data doesn't match size"):'Inlästa data för postfältet stämmer inte med fältets storlek',
 ('KeePass1Reader','Invalid entry creation time field size'):'Ogiltig storlek på fältet för postens skapandetid',
 ('KeePass1Reader','Invalid entry modification time field size'):'Ogiltig storlek på fältet för postens ändringstid',
 ('KeePass1Reader','Invalid entry expiry time field size'):'Ogiltig storlek på fältet för postens förfallotid',
 ('KeePass1Reader','Incomplete entry: No UUID or group ID'):'Ofullständig post: UUID eller grupp-ID saknas',
 ('KeyComponentWidget','Key Component set, click to change or remove'):'Nyckelkomponenten är angiven. Klicka för att ändra eller ta bort den.',
}
token=next(x.split('=',1)[1].strip() for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();h={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'};ledger=[]
for slug,rid in R.items():
 p=B/slug;rows=json.loads((p/'rows.json').read_text());ch=[]
 for n,x in enumerate(rows[1250:1300],1251):
  old=x['target'];v=fix.get((x['context'],x['source']),old)
  if v!=old:x['target']=v;x['target_batch_1251_1300_before']=old;ch.append(x)
  ledger.append({'row':n,'resource':slug,'id':x['id'],'context':x['context'],'source':x['source'],'target':v,'decision':'retained after bilingual review' if v==old else 'corrected after bilingual review','changed':v!=old})
 (p/'rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');po=polib.POFile();po.metadata={'Project-Id-Version':'KeePassXC','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
 for x in rows:po.append(polib.POEntry(msgctxt=x['id'],msgid=x['source'],msgstr=x['target']))
 po.save(str(p/'keepassxc-reviewed.sv.po'));(p/'targets-final.txt').write_text('\n'.join(x['target'] for x in rows)+'\n')
 for i in range(0,len(ch),75):
  q=s.patch('https://rest.api.transifex.com/resource_translations',headers=h,json={'data':[{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}} for x in ch[i:i+75]]},timeout=90);q.raise_for_status()
 print(slug,'reviewed',50,'rows, changed',len(ch))
path=B/'bilingual-review-ledger.json';prior=json.loads(path.read_text());prior.extend(ledger);path.write_text(json.dumps(prior,ensure_ascii=False,indent=2)+'\n')
