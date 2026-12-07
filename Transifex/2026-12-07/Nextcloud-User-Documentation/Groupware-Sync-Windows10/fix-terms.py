import json,subprocess
from pathlib import Path
import requests,polib
b=Path(__file__).parent;rows=json.loads((b/'reviewed-rows.json').read_text());repls={
'Rulla längst ned i dialogrutan och välj ”Avancerade postlådeinställningar”. Rulla sedan längst ned i dialogrutan igen och klistra in din CalDAV-URL i fältet ”Kalenderserver (CalDAV)”.':'Rulla längst ned i dialogrutan och välj ”Avancerade inställningar för postlåda”. Rulla sedan längst ned i dialogrutan igen och klistra in din CalDAV-URL i fältet ”Kalenderserver (CalDAV)”.',
'Rulla längst ned i dialogrutan på skärmen ”Avancerade postlådeinställningar” och klistra in din CardDAV-URL i fältet ”Kontakterserver (CardDAV)”.':'Rulla längst ned i dialogrutan på skärmen ”Avancerade inställningar för postlåda” och klistra in din CardDAV-URL i fältet ”Server för kontakter (CardDAV)”.',
'Ersätt sökvägsdelen ”principals” i URL:en med ”addressbooks”.':'Byt ut ”principals” mot ”addressbooks” i sökvägen.'}
token=next(line.split('=',1)[1].strip() for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='));s=requests.Session();s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'})
updates=[]
for x in rows:
 if x['target'] in repls:
  x['target']=x['target_other']=repls[x['target']];updates.append(x)
for x in updates:
 r=s.patch('https://rest.api.transifex.com/resource_translations',json={'data':[{'type':'resource_translations','id':x['id'],'attributes':{'strings':{'other':x['target']}}}]},timeout=60);r.raise_for_status()
s.headers['Accept']='application/vnd.api+json';url='https://rest.api.transifex.com/resource_translations';params={'filter[resource]':rows[0]['resource'],'filter[language]':'l:sv'};data=[]
while url:
 r=s.get(url,params=params,timeout=60);r.raise_for_status();d=r.json();data+=d['data'];url=d.get('links',{}).get('next');params=None
actual={x['id']:x['attributes'] for x in data}
for x in rows:
 x['readback_verified']=(actual[x['id']].get('strings')or{}).get('other')==x['target'];x['reviewed_after']=actual[x['id']].get('reviewed',False)
 if not x['readback_verified']:raise RuntimeError('readback mismatch '+x['id'])
for f in ['reviewed-rows.json','after.json','review-receipt.json']:
 p=b/f;obj=json.loads(p.read_text());rs=obj if isinstance(obj,list) else obj['rows']
 for x in rs:
  y=next(z for z in rows if z['id']==x['id']);x.update({k:y[k] for k in ['target','target_other','readback_verified','reviewed_after']})
 p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
po=polib.pofile(str(b/'groupware-sync-windows10.sv.po'))
for x in updates:next(e for e in po if e.msgctxt==x['id']).msgstr=x['target']
po.save(str(b/'groupware-sync-windows10.sv.po'));(b/'targets.txt').write_text('\n'.join(x['target'] for x in rows)+'\n')
for label,cmd in [('lint',['l10n-lint','--language','sv','--format','json',str(b/'groupware-sync-windows10.sv.po')]),('msgfmt',['msgfmt','--check','--statistics',str(b/'groupware-sync-windows10.sv.po')]),('style',['tools/svlang/.venv/bin/svlang','skrivregler','--file',str(b/'groupware-sync-windows10.sv.po'),'--enable-interpunktion']),('anglicisms',['tools/svlang/.venv/bin/svlang','svengelska','--file',str(b/'groupware-sync-windows10.sv.po')])]:
 p=subprocess.run(cmd,capture_output=True,text=True);print(label,p.returncode,p.stdout+p.stderr)
 if p.returncode:raise SystemExit(p.returncode)
 if label=='lint':
  lint=json.loads(p.stdout);(b/'l10n-lint.json').write_text(json.dumps(lint,ensure_ascii=False,indent=2)+'\n');
  if lint.get('errors') or lint.get('warnings'):raise SystemExit(2)
 if label=='msgfmt':(b/'msgfmt.txt').write_text(p.stdout+p.stderr)
 if label=='style':(b/'svlang-style.txt').write_text(p.stdout+p.stderr)
 if label=='anglicisms':(b/'svlang-anglicisms.txt').write_text(p.stdout+p.stderr)
h=subprocess.run(['hunspell','-d','tools/hunspell-sv/sv_SE_expanded','-l'],input=(b/'targets.txt').read_text(),capture_output=True,text=True);(b/'hunspell.txt').write_text(h.stdout+h.stderr);print('hunspell',len(set(h.stdout.split())),'unique flags')
rec=json.loads((b/'review-receipt.json').read_text());rec['rows']=rows;rec['readback_verified']=all(x['readback_verified'] for x in rows);rec['checks']['l10n_lint']=json.loads((b/'l10n-lint.json').read_text());rec['checks']['hunspell']={'exit_code':h.returncode,'unknown_words':sorted(set(h.stdout.split())),'stderr':h.stderr};(b/'review-receipt.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n');(b.parent.parent/'nextcloud-groupware-sync-windows10-review-receipt.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n');print('FIXED',len(updates),'readback',rec['readback_verified'])
