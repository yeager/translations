import json,pathlib,requests,polib
B=pathlib.Path(__file__).parent
R={'develop':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--develop','stable-2.8':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--master'}
fix={
 ('QObject','Invalid password generator after applying all options'):'Lösenordsgeneratorn blev ogiltig när alla alternativ tillämpades.',
 ('QObject','Import the contents of an XML database.'):'Importera innehållet i en XML-databas.',
 ('QObject','Path of the XML database export.'):'Sökväg till den exporterade XML-databasen.',
 ('QObject','Recursively list the elements of the group.'):'Lista gruppens innehåll rekursivt.',
 ('QObject','Path of the group to list. Default is /'):'Sökväg till gruppen som ska listas. Standardvärde: /',
 ('QObject','Key file of the database to merge from.'):'Nyckelfil för källdatabasen.',
 ('QObject','Deactivate password key for the database to merge from.'):'Inaktivera lösenordsnyckeln för källdatabasen.',
 ('QObject','Only print the changes detected by the merge operation.'):'Visa endast ändringarna som upptäcks vid sammanfogningen.',
 ('QObject','Path of the database to merge from.'):'Sökväg till källdatabasen.',
 ('QObject','Error reading merge file:\n%1'):'Fel vid läsning av sammanfogningsfilen:\n%1',
 ('QObject','Successfully merged %1 into %2.'):'%1 har sammanfogats med %2.',
 ('QObject','Database was not modified by merge operation.'):'Databasen ändrades inte vid sammanfogningen.',
 ('QObject','Moves an entry to a new group.'):'Flyttar en post till en ny grupp.',
 ('QObject','Path of the entry to remove.'):'Sökväg till posten som ska tas bort.',
 ('QObject','Successfully deleted entry %1.'):'Posten %1 har tagits bort.',
 ('QObject','Show all the attributes of the entry.'):'Visa postens alla attribut.',
}
token=next(x.split('=',1)[1].strip() for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();h={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'};ledger=[]
dev=json.loads((B/'develop'/'rows.json').read_text());keys={(x['context'],x['source']) for x in dev[1950:2000]}
for slug,rid in R.items():
 p=B/slug;rows=json.loads((p/'rows.json').read_text());selected=rows[1950:2000] if slug=='develop' else [x for x in rows if (x['context'],x['source']) in keys];ch=[]
 for x in selected:
  old=x['target'];v=fix.get((x['context'],x['source']),old)
  if v!=old:x['target']=v;x['target_batch_1951_2000_before']=old;ch.append(x)
  ledger.append({'row':None,'resource':slug,'id':x['id'],'context':x['context'],'source':x['source'],'target':v,'decision':'corrected after bilingual review' if v!=old else 'retained after bilingual review','changed':v!=old})
 (p/'rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');po=polib.POFile();po.metadata={'Project-Id-Version':'KeePassXC','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
 for x in rows:
  e=polib.POEntry(msgctxt=x['id'],msgid=x['source'],msgstr=x['target'])
  if x.get('plural_targets'):e.msgid_plural=x['source'];e.msgstr_plural={0:x['plural_targets']['one'],1:x['plural_targets']['other']}
  po.append(e)
 po.save(str(p/'keepassxc-reviewed.sv.po'));(p/'targets-final.txt').write_text('\n'.join(x['target'] for x in rows)+'\n')
 for i in range(0,len(ch),75):
  q=s.patch('https://rest.api.transifex.com/resource_translations',headers=h,json={'data':[{'id':x['id'],'type':'resource_translations','attributes':{'strings':x.get('plural_targets',{'other':x['target']})}} for x in ch[i:i+75]]},timeout=90);q.raise_for_status()
 print(slug,'reviewed',len(selected),'rows; changed',len(ch))
lp=B/'bilingual-review-ledger.json';l=json.loads(lp.read_text());offset=1950
for slug in R:
 count=0
 for e in ledger:
  if e['resource']==slug:e['row']=offset+1+count;count+=1
l.extend(ledger);lp.write_text(json.dumps(l,ensure_ascii=False,indent=2)+'\n')
