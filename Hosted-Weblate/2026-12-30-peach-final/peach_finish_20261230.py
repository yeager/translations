import json,time,sys,collections,re,subprocess
from pathlib import Path
import requests,polib
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
out=Path('peach-final-review-20261230');out.mkdir(exist_ok=True)
data=json.loads(Path('peach-live-remaining.json').read_text())
translations={
238902648:' · {{count, number}} medverkande',
238902663:' · Hittad av ”{{name}}”',
238902673:', ',
238903018:' · {{count, number}} behåller befintlig koppling',
238903040:' (totalt {{total, number}})',
238903098:' (totalt {{total, number}})',
238903824:'Metadata saknas: ',
238903852:' {{count, number}} fil hör även till andra profiler och försvinner från dem vid permanent radering.',
238904391:'. ',
238904392:'. ',
238904393:', ',
238904412:'Officiell webbplats: ',
238906390:', ',
238906512:'; ',
238906525:' Bildstorleken stämde inte med förhandskontrollen: {{count}}',
238906526:' Fullständiga hämtningar misslyckades: {{count}}',
238906527:' Bilder som inte kunde avkodas: {{count}}',
238906528:' Platshållare för ”Kommer snart”: {{count}}',
238906529:' Förfrågningar om bildhuvuden misslyckades: {{count}}',
238906531:' Bilder smalare än 700 px: {{count}}',
238906533:' Den befintliga bilden behölls.',
238906832:' (matchade aliaset {{alias}})',
238906945:'; ',
238906952:', ',
238906966:'; ',
238906967:', ',
238906968:', ',
238907036:'  {{seconds}} s  {{files}} filer  {{size}} TB',
238907162:'; ',
238907569:', ',
238907570:'; ',
238907738:'Avinstallationsmålet innehåller en länk: ',
238907739:'Avinstallationsmålet är en länk: ',
238907740:'Kunde inte radera: ',
238907741:': ',
238907742:'Orsak: ',
238907743:'Detaljer loggas i ',
238900064:', ',
238900065:'; ',
238900134:' (',
238900290:'.',
238902257:'…',
}
def flat(x,p=''):
 if isinstance(x,dict):
  for k,v in x.items():yield from flat(v,p+'.'+k if p else k)
 else:yield p,x
audit=[];po=polib.POFile();po.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
for group,rows in data.items():
 c=group.split(':')[0]
 if not rows:continue
 r=s.get(f'https://hosted.weblate.org/api/translations/peach/{c}/en/file/',timeout=60);r.raise_for_status()
 en=dict(flat(r.json()))
 for u in rows:
  i=u['id'];t=translations[i];k=u['context'];src=en.get(k)
  if src is None:src=en.get(k+'_other') or en.get(k+'_one')
  assert isinstance(src,str),(c,k)
  assert collections.Counter(re.findall(r'\{\{[^{}]+\}\}',src))==collections.Counter(re.findall(r'\{\{[^{}]+\}\}',t)),k
  audit.append(dict(id=i,component=c,context=k,source=src,original=u['source'],before=u['target'],after=t,url=u['url']))
  po.append(polib.POEntry(msgctxt=k,msgid=src,msgstr=t))
assert len(audit)==len(translations)
po.save(str(out/'delta.po'))
(out/'audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
(out/'text.txt').write_text('\n'.join(x['after'] for x in audit))
for name,cmd in {'msgfmt':['msgfmt','--check-format','-o','/dev/null',str(out/'delta.po')],'lint':['l10n-lint','--format','json',str(out/'delta.po')],'hunspell':['hunspell','-d','sv_SE','-l'],'svlang':['svlang','--json','check','--file',str(out/'text.txt')],'svengelska':['svlang','--json','svengelska','--file',str(out/'text.txt')]}.items():
 p=subprocess.run(cmd,input=(out/'text.txt').read_text() if name=='hunspell' else None,text=True,capture_output=True,timeout=90)
 (out/(name+'.out')).write_text(p.stdout);(out/(name+'.err')).write_text(p.stderr)
 if name=='msgfmt':assert p.returncode==0,p.stderr
 if name=='lint':assert json.loads(p.stdout)['errors']==0,p.stdout[:400]
print('Prepared',len(audit),flush=True)
if '--submit' not in sys.argv:sys.exit()
for x in audit:
 r=s.get(x['url'],timeout=60);r.raise_for_status();u=r.json()
 assert u['source']==x['original'] and u['target']==x['before'] and u['state']==0,(x['id'],u['state'])
 r=s.patch(x['url'],json={'target':[x['after']],'state':20},timeout=60);r.raise_for_status()
 time.sleep(.2)
for x in audit:
 r=s.get(x['url'],timeout=60);r.raise_for_status()
 assert r.json()['target']==[x['after']],x['id']
(out/'verification.json').write_text(json.dumps({'verified':len(audit)},indent=2)+'\n')
print('Verified',len(audit),flush=True)
