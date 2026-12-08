import json,pathlib,requests,polib
B=pathlib.Path(__file__).parent;R={'develop':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--develop','stable-2.8':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--master'}
fix={
 ('EditGroupWidgetKeeShare','Your KeePassXC version does not support sharing this container type.\nSupported extensions are: %1.'):'Din KeePassXC-version stöder inte delning av den här behållartypen.\nFiländelser som stöds är: %1.',
 ('EditGroupWidgetKeeShare','Maintain group structure with shared database'):'Behåll gruppstrukturen i den delade databasen',
 ('EditGroupWidgetMain','Toggle expiration'):'Aktivera eller inaktivera förfallodatum',
 ('EditGroupWidgetMain','Use default Auto-Type sequence of parent group'):'Använd den överordnade gruppens standardautoskrivsekvens',
 ('EditGroupWidgetMain','Auto-Type toggle for this and sub groups'):'Reglage för autoskriv i den här gruppen och dess undergrupper',
 ('EditGroupWidgetMain','Default auto-type sequence field'):'Fält för standardautoskrivsekvens',
 ('EditGroupWidgetMain','Set default Auto-Type sequence'):'Ange standardautoskrivsekvens',
 ('EditWidgetIcons','Set the URL to use to search for a favicon'):'Ange vilken webbadress som ska användas för att söka efter en favikon',
 ('EditWidgetIcons','Favicon URL'):'Webbadress för favikon',
 ('EditWidgetIcons','Download favicon for URL'):'Hämta favikon för webbadressen',
}
token=next(x.split('=',1)[1].strip() for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();h={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'};ledger=[]
for slug,rid in R.items():
 p=B/slug;rows=json.loads((p/'rows.json').read_text());ch=[]
 for n,x in enumerate(rows[850:900],851):
  old=x['target'];v=fix.get((x['context'],x['source']),old)
  if v!=old:x['target']=v;x['target_batch_851_900_before']=old;ch.append(x)
  ledger.append({'row':n,'resource':slug,'id':x['id'],'context':x['context'],'source':x['source'],'target':v,'decision':'retained after bilingual review' if v==old else 'corrected after bilingual review','changed':v!=old})
 (p/'rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');po=polib.POFile();po.metadata={'Project-Id-Version':'KeePassXC','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
 for x in rows:po.append(polib.POEntry(msgctxt=x['id'],msgid=x['source'],msgstr=x['target']))
 po.save(str(p/'keepassxc-reviewed.sv.po'));(p/'targets-final.txt').write_text('\n'.join(x['target'] for x in rows)+'\n')
 for i in range(0,len(ch),75):
  q=s.patch('https://rest.api.transifex.com/resource_translations',headers=h,json={'data':[{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}} for x in ch[i:i+75]]},timeout=90);q.raise_for_status()
 print(slug,'reviewed',50,'rows, changed',len(ch))
path=B/'bilingual-review-ledger.json';prior=json.loads(path.read_text());prior.extend(ledger);path.write_text(json.dumps(prior,ensure_ascii=False,indent=2)+'\n')
