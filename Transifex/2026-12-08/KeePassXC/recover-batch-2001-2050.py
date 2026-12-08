import json,pathlib,requests,polib
B=pathlib.Path(__file__).parent
R={'develop':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--develop','stable-2.8':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--master'}
plurals={
 'Password is used %1 time(s)':{'one':'Antal gånger lösenordet används: %1','other':'Antal gånger lösenordet används: %1'},
 'Password expires in %1 day(s)':{'one':'Antal dagar tills lösenordet upphör att gälla: %1','other':'Antal dagar tills lösenordet upphör att gälla: %1'},
}
token=next(x.split('=',1)[1].strip() for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();h={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'};ledger=[]
dev=json.loads((B/'develop'/'rows.json').read_text());keys={(x['context'],x['source']) for x in dev[2000:2050]}
for slug,rid in R.items():
 p=B/slug;rows=json.loads((p/'rows.json').read_text());selected=rows[2000:2050] if slug=='develop' else [x for x in rows if (x['context'],x['source']) in keys];ch=[]
 for x in selected:
  if x['source'] in plurals:x['plural_targets']=plurals[x['source']]
  if 'target_batch_2001_2050_before' in x:ch.append(x)
  ledger.append({'row':None,'resource':slug,'id':x['id'],'context':x['context'],'source':x['source'],'target':x['target'],'decision':'corrected after bilingual review' if 'target_batch_2001_2050_before' in x else 'retained after bilingual review','changed':'target_batch_2001_2050_before' in x})
 (p/'rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');po=polib.POFile();po.metadata={'Project-Id-Version':'KeePassXC','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
 for x in rows:
  e=polib.POEntry(msgctxt=x['id'],msgid=x['source'],msgstr=x['target'])
  if x.get('plural_targets'):e.msgid_plural=x['source'];e.msgstr_plural={0:x['plural_targets']['one'],1:x['plural_targets']['other']}
  po.append(e)
 po.save(str(p/'keepassxc-reviewed.sv.po'));(p/'targets-final.txt').write_text('\n'.join(x['target'] for x in rows)+'\n')
 for i in range(0,len(ch),75):
  data=[{'id':x['id'],'type':'resource_translations','attributes':{'strings':x.get('plural_targets',{'other':x['target']})}} for x in ch[i:i+75]]
  q=s.patch('https://rest.api.transifex.com/resource_translations',headers=h,json={'data':data},timeout=90)
  if not q.ok:raise RuntimeError(f'{slug}: {q.status_code} {q.text}')
 print(slug,'reviewed',len(selected),'rows; changed',len(ch))
lp=B/'bilingual-review-ledger.json';l=json.loads(lp.read_text());offset=2000
for slug in R:
 count=0
 for e in ledger:
  if e['resource']==slug:e['row']=offset+1+count;count+=1
l.extend(ledger);lp.write_text(json.dumps(l,ensure_ascii=False,indent=2)+'\n')
