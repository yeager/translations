import json,pathlib,requests,polib
B=pathlib.Path(__file__).parent
R={'develop':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--develop','stable-2.8':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--master'}
fix={
 ('QObject','Do you really want to permanently delete the entry "%1"?'):'Vill du verkligen ta bort posten ”%1” permanent?',
 ('QObject','Confirm Delete Plugin Data'):'Bekräfta borttagning av data för insticksmoduler',
 ('ReportsWidgetBrowserStatistics','Double-click entries to edit.'):'Dubbelklicka på en post för att redigera den.',
 ('ReportsWidgetBrowserStatistics','List of entry URLs'):'Lista över posternas webbadresser',
 ('ReportsWidgetBrowserStatistics','Entry has no URLs set'):'Posten har ingen webbadress angiven',
 ('ReportsWidgetBrowserStatistics','Allowed URLs'):'Tillåtna webbadresser',
 ('ReportsWidgetBrowserStatistics','Denied URLs'):'Blockerade webbadresser',
 ('ReportsWidgetBrowserStatistics','No entries with a URL, or none has browser extension settings saved.'):'Det finns inga poster med en webbadress, eller så har ingen av dem sparade inställningar för webbläsartillägget.',
 ('ReportsWidgetBrowserStatistics','URLs'):'Webbadresser',
 ('ReportsWidgetBrowserStatistics','Only show entries that have a URL'):'Visa endast poster som har en webbadress',
}
token=next(x.split('=',1)[1].strip() for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();h={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'};ledger=[]
dev=json.loads((B/'develop'/'rows.json').read_text());keys={(x['context'],x['source']) for x in dev[2200:2250]}
for slug,rid in R.items():
 p=B/slug;rows=json.loads((p/'rows.json').read_text());selected=rows[2200:2250] if slug=='develop' else [x for x in rows if (x['context'],x['source']) in keys];ch=[]
 for x in selected:
  old=x['target'];v=fix.get((x['context'],x['source']),old)
  if v!=old:x['target']=v;x['target_batch_2201_2250_before']=old;ch.append(x)
  e={'row':None,'resource':slug,'id':x['id'],'context':x['context'],'source':x['source'],'target':v,'decision':'corrected after bilingual review' if v!=old else 'retained after bilingual review','changed':v!=old}
  if x.get('plural_targets'):e.update({'plural_targets':x['plural_targets'],'plural_reviewed':True})
  ledger.append(e)
 (p/'rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');po=polib.POFile();po.metadata={'Project-Id-Version':'KeePassXC','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
 for x in rows:
  en=polib.POEntry(msgctxt=x['id'],msgid=x['source'],msgstr=x['target'])
  if x.get('plural_targets'):en.msgid_plural=x['source'];en.msgstr_plural={0:x['plural_targets']['one'],1:x['plural_targets']['other']}
  po.append(en)
 po.save(str(p/'keepassxc-reviewed.sv.po'));(p/'targets-final.txt').write_text('\n'.join(x['target'] for x in rows)+'\n')
 for i in range(0,len(ch),75):
  q=s.patch('https://rest.api.transifex.com/resource_translations',headers=h,json={'data':[{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}} for x in ch[i:i+75]]},timeout=90);q.raise_for_status()
 print(slug,'reviewed',len(selected),'rows; changed',len(ch))
lp=B/'bilingual-review-ledger.json';l=json.loads(lp.read_text());offset=2200
for slug in R:
 count=0
 for e in ledger:
  if e['resource']==slug:e['row']=offset+1+count;count+=1
l.extend(ledger);lp.write_text(json.dumps(l,ensure_ascii=False,indent=2)+'\n')
