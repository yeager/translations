import json,pathlib,requests,polib
B=pathlib.Path(__file__).parent
R={'develop':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--develop','stable-2.8':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--master'}
fix={
 ('QObject','Path of the entry to edit.'):'Sökväg till posten som ska redigeras.',
 ('QObject','Successfully edited entry %1.'):'Posten %1 har redigerats.',
 ('QObject','Password for which to estimate the entropy.'):'Lösenord vars entropi ska uppskattas.',
 ('QObject','Estimate the entropy of a password.'):'Uppskatta entropin hos ett lösenord.',
 ('QObject','Type: Bruteforce'):'Typ: Uttömmande sökning',
 ('QObject','Type: Dict+Leet'):'Typ: Ordbok + leet',
 ('QObject','Type: User+Leet'):'Typ: Användarord + leet',
 ('QObject','Type: Repeated'):'Typ: Upprepad',
 ('QObject','Type: Spatial'):'Typ: Tangentbordsmönster',
 ('QObject','Type: Bruteforce(Rep)'):'Typ: Uttömmande sökning (upprepning)',
 ('QObject','Type: Dictionary(Rep)'):'Typ: Ordbok (upprepning)',
 ('QObject','Type: Dict+Leet(Rep)'):'Typ: Ordbok + leet (upprepning)',
 ('QObject','Type: User Words(Rep)'):'Typ: Användarord (upprepning)',
 ('QObject','Type: User+Leet(Rep)'):'Typ: Användarord + leet (upprepning)',
 ('QObject','Type: Repeated(Rep)'):'Typ: Upprepad (upprepning)',
 ('QObject','Type: Sequence(Rep)'):'Typ: Sekvens (upprepning)',
 ('QObject','Type: Spatial(Rep)'):'Typ: Tangentbordsmönster (upprepning)',
 ('QObject','Type: Date(Rep)'):'Typ: Datum (upprepning)',
 ('QObject','*** Password length (%1) != sum of length of parts (%2) ***'):'*** Lösenordets längd (%1) != summan av delarnas längd (%2) ***',
 ('QObject','Unsupported format %1'):'Formatet %1 stöds inte.',
 ('QObject','Use uppercase characters'):'Använd versaler',
 ('QObject','Exclude character set'):'Uteslut teckenuppsättning',
 ('QObject','Include characters from every selected group'):'Ta med tecken från varje vald grupp',
 ('QObject','Generate a new random password.'):'Generera ett nytt slumpmässigt lösenord.',
}
token=next(x.split('=',1)[1].strip() for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();h={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'};ledger=[]
dev=json.loads((B/'develop'/'rows.json').read_text());keys={(x['context'],x['source']) for x in dev[1900:1950]}
for slug,rid in R.items():
 p=B/slug;rows=json.loads((p/'rows.json').read_text());selected=rows[1900:1950] if slug=='develop' else [x for x in rows if (x['context'],x['source']) in keys];ch=[]
 for x in selected:
  old=x['target'];v=fix.get((x['context'],x['source']),old)
  if v!=old:x['target']=v;x['target_batch_1901_1950_before']=old;ch.append(x)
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
lp=B/'bilingual-review-ledger.json';l=json.loads(lp.read_text());offset=1900
for slug in R:
 count=0
 for e in ledger:
  if e['resource']==slug:e['row']=offset+1+count;count+=1
l.extend(ledger);lp.write_text(json.dumps(l,ensure_ascii=False,indent=2)+'\n')
