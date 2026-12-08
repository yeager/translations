import json,pathlib,requests,polib
B=pathlib.Path(__file__).parent
R={'develop':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--develop','stable-2.8':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--master'}
fix={
 ('QObject','Browser Plugin Failure'):'Fel i webbläsartillägget',
 ('QObject','Could not save the native messaging script file for %1.'):'Det gick inte att spara skriptfilen för den inbyggda meddelandefunktionen för %1.',
 ('QObject','URL for the entry.'):'Webbadress för posten.',
 ('QObject',"Prompt for the entry's password."):'Be om lösenordet för posten.',
 ('QObject','Add a new entry to a database.'):'Lägg till en ny post i en databas.',
 ('QObject','Cannot generate a password and prompt at the same time.'):'Det går inte att både generera ett lösenord och be om ett samtidigt.',
 ('QObject','Successfully added entry %1.'):'Posten %1 har lagts till.',
 ('QObject','Successfully added group %1.'):'Gruppen %1 har lagts till.',
 ('QObject','Check if any passwords have been publicly leaked. FILENAME must be the path of a file listing SHA-1 hashes of leaked passwords in HIBP format, as available from https://haveibeenpwned.com/Passwords.'):'Kontrollera om några lösenord har läckt ut offentligt. FILNAMN måste vara sökvägen till en fil med en lista över SHA-1-hashvärden för läckta lösenord i HIBP-format, som finns på https://haveibeenpwned.com/Passwords.',
 ('QObject','Path to okon-cli to search a formatted HIBP file'):'Sökväg till okon-cli för att söka i en HIBP-fil med rätt format',
 ('QObject','Cannot find HIBP file: %1'):'Det går inte att hitta HIBP-filen: %1',
 ('QObject','Evaluating database entries using okon…'):'Analyserar databasposterna med okon…',
 ('QObject','Evaluating database entries against HIBP file, this will take a while…'):'Jämför databasposterna med HIBP-filen. Det tar en stund…',
 ('QObject',"Password for '%1' has been leaked %2 time(s)!"):'Lösenordet för ”%1” har läckt ut %2 gånger!',
 ('QObject',"Password for '%1' has been leaked!"):'Lösenordet för ”%1” har läckt ut!',
 ('QObject','Successfully exported attachment %1 of entry %2 to %3.'):'Bilagan %1 från posten %2 exporterades till %3.',
}
token=next(x.split('=',1)[1].strip() for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();h={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'};ledger=[]
dev=json.loads((B/'develop'/'rows.json').read_text());keys={(x['context'],x['source']) for x in dev[1750:1800]}
for slug,rid in R.items():
 p=B/slug;rows=json.loads((p/'rows.json').read_text());selected=rows[1750:1800] if slug=='develop' else [x for x in rows if (x['context'],x['source']) in keys];ch=[]
 for x in selected:
  old=x['target'];v=fix.get((x['context'],x['source']),old)
  if v!=old:x['target']=v;x['target_batch_1751_1800_before']=old;ch.append(x)
  ledger.append({'resource':slug,'id':x['id'],'context':x['context'],'source':x['source'],'target':v,'decision':'retained after bilingual review' if v==old else 'corrected after bilingual review','changed':v!=old})
 (p/'rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');po=polib.POFile();po.metadata={'Project-Id-Version':'KeePassXC','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
 for x in rows:po.append(polib.POEntry(msgctxt=x['id'],msgid=x['source'],msgstr=x['target']))
 po.save(str(p/'keepassxc-reviewed.sv.po'));(p/'targets-final.txt').write_text('\n'.join(x['target'] for x in rows)+'\n')
 for i in range(0,len(ch),75):
  q=s.patch('https://rest.api.transifex.com/resource_translations',headers=h,json={'data':[{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}} for x in ch[i:i+75]]},timeout=90);q.raise_for_status()
 print(slug,'reviewed',len(selected),'rows; changed',len(ch))
lp=B/'bilingual-review-ledger.json';l=json.loads(lp.read_text());l.extend(ledger);lp.write_text(json.dumps(l,ensure_ascii=False,indent=2)+'\n')
