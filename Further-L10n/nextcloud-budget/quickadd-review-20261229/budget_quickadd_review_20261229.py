import requests, polib, pathlib, json, re, collections, subprocess, time
from auth import token
s=requests.Session()
s.headers['Authorization']='Token '+token()
base='https://hosted.weblate.org/api/translations/nextcloud-budget/budget/sv/file/'
def read():
 r=s.get(base,timeout=90);r.raise_for_status()
 return polib.pofile(r.content.decode('utf-8-sig'))
p=read()
changes={
 'Quick Add':'Snabbregistrering',
 'Quick Add Transaction':'Snabbregistrera transaktion',
 'Quick Add Page':'Sida för snabbregistrering',
 'Quick Add Page URL':'Webbadress till sidan för snabbregistrering',
 'Notify about negative cash flow predictions':'Avisera om prognoser för negativt kassaflöde',
 'Recalculates all account balances from their opening balance and transaction history. Use this if account balances appear incorrect.':'Beräknar om alla kontosaldon utifrån ingående saldo och transaktionshistoriken. Använd detta om kontosaldona verkar felaktiga.',
 'Avalanche (highest rate first)':'Lavinmetoden (högsta räntan först)',
 'Snowball (smallest balance first)':'Snöbollsmetoden (lägsta saldot först)',
 'Avalanche saves the most interest. Snowball pays off small debts first for motivation.':'Lavinmetoden sparar mest i ränta. Snöbollsmetoden betalar av små skulder först för att ge motivation.',
}
o=pathlib.Path('budget-quickadd-review-20261229');o.mkdir(exist_ok=True)
q=polib.POFile();q.metadata=p.metadata
audit=[]
for src,new in changes.items():
 e=p.find(src)
 if not e or e.msgstr==new: continue
 assert not e.msgid_plural and not e.msgctxt
 audit.append({'source':src,'before':e.msgstr,'after':new})
 q.append(polib.POEntry(msgid=src,msgstr=new))
q.save(str(o/'delta.po'))
(o/'text.txt').write_text('\n'.join(x['after'] for x in audit))
results={}
for name,cmd in {'msgfmt':['msgfmt','--check-format','-o','/dev/null',str(o/'delta.po')],'lint':['l10n-lint','--format','json',str(o/'delta.po')],'hunspell':['hunspell','-d','sv_SE','-l'],'svlang':['svlang','--json','check','--file',str(o/'text.txt')],'svengelska':['svlang','--json','svengelska','--file',str(o/'text.txt')]}.items():
 r=subprocess.run(cmd,input=(o/'text.txt').read_text() if name=='hunspell' else None,text=True,capture_output=True,timeout=90)
 (o/(name+'.out')).write_text(r.stdout);(o/(name+'.err')).write_text(r.stderr);results[name]=r.returncode
assert results['msgfmt']==results['lint']==0,results
assert audit
# Check for changes since snapshot before writing.
v=read()
assert all(v.find(x['source']).msgstr==x['before'] for x in audit)
with (o/'delta.po').open('rb') as f:
 r=s.post(base,files={'file':('sv.po',f,'text/x-po')},data={'method':'translate','conflicts':'replace-translated'},timeout=120)
r.raise_for_status()
time.sleep(3)
v=read()
assert all(v.find(x['source']).msgstr==x['after'] for x in audit)
(o/'audit.json').write_text(json.dumps({'changes':audit,'checks':results,'verified':True,'response':r.json()},ensure_ascii=False,indent=2))
print('Verified',len(audit))
