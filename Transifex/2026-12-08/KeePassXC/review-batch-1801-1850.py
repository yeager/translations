import json,pathlib,requests,polib
B=pathlib.Path(__file__).parent
R={'develop':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--develop','stable-2.8':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--master'}
fix={
 ('QObject','Name of the attachment to be added.'):'Namn på bilagan som ska läggas till.',
 ('QObject','Path of the attachment to be imported.'):'Sökväg till bilagan som ska importeras.',
 ('QObject','Attachment %1 already exists for entry %2.'):'Bilagan %1 finns redan i posten %2.',
 ('QObject','Successfully imported attachment %1 as %2 to entry %3.'):'Bilagan %1 har importerats som %2 till posten %3.',
 ('QObject','Successfully removed attachment %1 from entry %2.'):'Bilagan %1 har tagits bort från posten %2.',
 ('QObject','Must match only one entry, otherwise a list of possible matches is shown.'):'Måste matcha exakt en post. Annars visas en lista med möjliga träffar.',
 ('QObject','Timeout before clearing the clipboard (default is %1 seconds, set to 0 for unlimited).'):'Tidsgräns innan urklippet rensas (standard: %1 sekunder; 0 innebär obegränsad tid).',
 ('QObject','Invalid timeout value %1.'):'Ogiltigt tidsgränsvärde %1.',
 ('QObject','Entry with path %1 has no TOTP set up.'):'Ingen TOTP har konfigurerats för posten med sökvägen %1.',
 ('QObject','ERROR: attribute %1 is ambiguous, it matches %2.'):'FEL: attributet %1 är tvetydigt och matchar %2.',
 ('QObject','Silence password prompt and other secondary outputs.'):'Tysta lösenordsfrågan och andra sekundära meddelanden.',
 ('QObject','Benchmarking key derivation function for %1ms delay.'):'Prestandamäter nyckelhärledningsfunktionen vid en fördröjning på %1 ms.',
 ('QObject','Setting %1 rounds for key derivation function.'):'Ställer in nyckelhärledningsfunktionen på %1 rundor.',
 ('QObject','error while setting database key derivation settings.'):'Det uppstod ett fel när databasens inställningar för nyckelhärledning skulle anges.',
}
token=next(x.split('=',1)[1].strip() for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();h={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'};ledger=[]
dev=json.loads((B/'develop'/'rows.json').read_text());keys={(x['context'],x['source']) for x in dev[1800:1850]}
for slug,rid in R.items():
 p=B/slug;rows=json.loads((p/'rows.json').read_text());selected=rows[1800:1850] if slug=='develop' else [x for x in rows if (x['context'],x['source']) in keys];ch=[]
 for x in selected:
  old=x['target'];v=fix.get((x['context'],x['source']),old)
  if v!=old:x['target']=v;x['target_batch_1801_1850_before']=old;ch.append(x)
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
lp=B/'bilingual-review-ledger.json';l=json.loads(lp.read_text());offset=1800
for e in ledger:e['row']=offset+1+sum(1 for z in ledger[:ledger.index(e)] if z['resource']==e['resource'])
l.extend(ledger);lp.write_text(json.dumps(l,ensure_ascii=False,indent=2)+'\n')
