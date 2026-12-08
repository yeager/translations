import json,pathlib,requests,polib,datetime
B=pathlib.Path(__file__).parent
R={'develop':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--develop','stable-2.8':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--master'}
fix={
 ('QObject','Purged %n icon(s) from the database.'):{'one':'Rensade bort %n ikon från databasen.','other':'Rensade bort %n ikoner från databasen.'},
 ('QObject','Delete plugin data from the selected entry(s)?'):{'one':'Vill du ta bort data för insticksmoduler från den markerade posten?','other':'Vill du ta bort data för insticksmoduler från de markerade posterna?'},
 ('QObject','Delete plugin data from Entry(s)…'):{'one':'Ta bort data för insticksmoduler från posten…','other':'Ta bort data för insticksmoduler från posterna…'},
}
token=next(x.split('=',1)[1].strip() for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();h={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'};audit=[]
# Hydrate every resource's plural forms from the verified live API snapshot and review them together.
dev=json.loads((B/'develop'/'rows.json').read_text());d_live=json.loads((B/'develop'/'live-readback-final.json').read_text());d_by={x['id']:x['attributes']['strings'] for x in d_live};plural_keys={(x['context'],x['source']) for x in dev if 'one' in d_by.get(x['id'],{})}
for slug,rid in R.items():
 p=B/slug;rows=json.loads((p/'rows.json').read_text());live=json.loads((p/'live-readback-final.json').read_text());by={x['id']:x['attributes']['strings'] for x in live};ch=[]
 for x in rows:
  forms=by.get(x['id'],{})
  if 'one' not in forms:continue
  desired={'one':forms['one'],'other':forms['other']};k=(x['context'],x['source'])
  if k in fix:desired=fix[k]
  if slug=='stable-2.8' and k in fix:
   dx=next(z for z in dev if (z['context'],z['source'])==k);desired=dx['plural_targets'] if dx.get('plural_targets') else desired
  x['plural_targets']=desired;x['target']=desired['other']
  if forms!=desired:ch.append({'id':x['id'],'type':'resource_translations','attributes':{'strings':desired}})
  audit.append({'resource':slug,'id':x['id'],'context':x['context'],'source':x['source'],'one':desired['one'],'other':desired['other'],'changed':forms!=desired})
 (p/'rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 po=polib.POFile();po.metadata={'Project-Id-Version':'KeePassXC','Report-Msgid-Bugs-To':'','POT-Creation-Date':'','PO-Revision-Date':datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M%z'),'Last-Translator':'','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
 for x in rows:
  e=polib.POEntry(msgctxt=x['id'],msgid=x['source'],msgstr=x['target'])
  if x.get('plural_targets'):e.msgid_plural=x['source'];e.msgstr_plural={0:x['plural_targets']['one'],1:x['plural_targets']['other']}
  po.append(e)
 po.save(str(p/'keepassxc-reviewed.sv.po'));(p/'targets-final.txt').write_text('\n'.join(x['target'] for x in rows)+'\n')
 for i in range(0,len(ch),75):
  q=s.patch('https://rest.api.transifex.com/resource_translations',headers=h,json={'data':ch[i:i+75]},timeout=90);q.raise_for_status()
 print(slug,'plural entries reviewed',sum(1 for x in rows if x.get('plural_targets')),'plural changes',len(ch))
(B/'plural-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
# Attach plural-form decisions to the existing row ledger.
lp=B/'bilingual-review-ledger.json';l=json.loads(lp.read_text());byid={(x['resource'],x['id']):x for x in l}
for a in audit:
 e=byid.get((a['resource'],a['id']))
 if e:e['plural_targets']={'one':a['one'],'other':a['other']};e['plural_reviewed']=True
lp.write_text(json.dumps(l,ensure_ascii=False,indent=2)+'\n')
