import json,re,subprocess
from pathlib import Path
import requests,polib
b=Path(__file__).parent;rid='o:nextcloud:p:nextcloud-user-documentation:r:user-manual-locale-source-user-2fa-pot--master'
token=next(line.split('=',1)[1].strip() for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='));s=requests.Session();s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'})
def get_all(path,params):
 url='https://rest.api.transifex.com/'+path;out=[]
 while url:
  r=s.get(url,params=params,timeout=60);r.raise_for_status();d=r.json();out+=d['data'];url=d.get('links',{}).get('next');params=None
 return out
ss=get_all('resource_strings',{'filter[resource]':rid});sm={x['id']:x for x in ss};tt=get_all('resource_translations',{'filter[resource]':rid,'filter[language]':'l:sv'});rows=[]
for t in tt:
 a=sm[t['relationships']['resource_string']['data']['id']]['attributes'];v=t['attributes'];rows.append({'id':t['id'],'resource':rid,'key':a.get('key'),'source':(a.get('strings')or{}).get('other',''),'target_before':(v.get('strings')or{}).get('other',''),'reviewed_before':v.get('reviewed',False),'context':a.get('context'),'comment':a.get('developer_comment')})
before=b/'before.json'
if not before.exists():before.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
initial={x['id']:x.get('target',x.get('target_before','')) for x in json.loads(before.read_text())}
targets=[
'Använda tvåfaktorsautentisering',
'Tvåfaktorsautentisering (2FA) skyddar ditt Nextcloud-konto mot obehörig åtkomst genom att kräva två olika sätt att bekräfta din identitet. Det kan till exempel vara *något du vet* (som ett lösenord) och *något du har*, till exempel en fysisk säkerhetsnyckel. Den första faktorn är vanligtvis ditt lösenord. Den andra kan vara ett SMS som du tar emot eller en kod som du skapar på telefonen eller en annan enhet (*något du har*). Nextcloud stöder flera olika faktorer, och fler kan läggas till.',
'När administratören har aktiverat en app för tvåfaktorsautentisering kan du aktivera och konfigurera den i :doc:`personliga inställningar <userpreferences>`.',
'Konfigurera tvåfaktorsautentisering',
'Öppna dina personliga inställningar och leta upp inställningen **Tvåfaktorsautentisering**. I det här exemplet används TOTP, en tidsbaserad kod som är kompatibel med Google Authenticator:',
'TOTP-konfiguration.',
'Du ser din hemliga nyckel och en QR-kod som du kan skanna med TOTP-appen på telefonen eller en annan enhet. Beroende på appen eller verktyget skriver du in koden eller skannar QR-koden. Enheten visar sedan en inloggningskod som ändras var 30:e sekund.',
'Reservkoder om du förlorar den andra faktorn',
'Du bör alltid skapa reservkoder för tvåfaktorsautentisering. Om enheten med den andra faktorn blir stulen eller slutar fungera kan du använda en av koderna för att låsa upp kontot. Koden fungerar i praktiken som en reserv för den andra faktorn. Du hittar koderna i dina personliga inställningar under **Tvåfaktorsautentisering**. Välj *Skapa reservkoder*:',
'Generator för reservkoder för tvåfaktorsautentisering',
'Därefter visas en lista med engångsreservkoder:',
'Reservkoder för tvåfaktorsautentisering',
'Förvara koderna på ett säkert ställe där du hittar dem. Förvara dem inte tillsammans med din andra faktor, till exempel mobiltelefonen. Förvara dem separat så att du inte förlorar båda om du förlorar den ena.',
'Logga in med tvåfaktorsautentisering',
'När du har loggat ut och loggar in igen uppmanas du att ange TOTP-koden i webbläsaren. Om du har aktiverat fler än en andra faktor visas en skärm där du kan välja metod för den här inloggningen. Välj TOTP:',
'Välja metod för tvåfaktorsautentisering.',
'Ange koden nu:',
'Ange TOTP-koden vid inloggning.',
'Om koden är korrekt omdirigeras du till ditt Nextcloud-konto.',
'Eftersom koden är tidsbaserad är det viktigt att serverns och telefonens klockor går ungefär lika. Några sekunders avvikelse gör inget.',
'Använda tvåfaktorsautentisering med maskinvarutoken',
'Du kan använda maskinvarutoken för tvåfaktorsautentisering. Följande enheter är kända för att fungera:',
'TOTP-baserade:',
'`Nitrokey Pro <https://shop.nitrokey.com/shop/product/nitrokey-pro-2-3>`_',
'`Nitrokey Storage <https://shop.nitrokey.com/shop>`_',
'FIDO2-baserade:',
'`Nitrokey FIDO2 <https://shop.nitrokey.com/shop/product/nkfi2-nitrokey-fido2-55>`_',
'`Nitrokey FIDO U2F <https://shop.nitrokey.com/shop/product/nitrokey-fido-u2f-20>`_',
'Använda klientappar med tvåfaktorsautentisering',
'När tvåfaktorsautentisering har aktiverats kan klientappar inte längre ansluta med enbart ditt lösenord, om de inte också stöder tvåfaktorsautentisering. Skapa i stället enhetsspecifika lösenord för apparna. Mer information finns i :doc:`sessionshantering <session_management>`.',
'Att tänka på',
'Om du loggar in på Nextcloud med WebAuthn ska du inte använda samma token för tvåfaktorsautentisering, eftersom du då i praktiken bara använder en faktor.'
]
assert len(rows)==len(targets)==32
for x,t in zip(rows,targets):x['target_before']=initial.get(x['id'],'');x['target']=x['target_other']=t;x['reviewed_this_pass']=True;x['review_flag_status']='not_available_translator_role'
for x in rows:
 assert len(re.findall(r'\*\*',x['source']))==len(re.findall(r'\*\*',x['target'])),x['key']
(b/'reviewed-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');s.headers.update({'Content-Type':'application/vnd.api+json;profile="bulk"'});data=[{'type':'resource_translations','id':x['id'],'attributes':{'strings':{'other':x['target']}}} for x in rows]
for off in range(0,len(data),50):
 r=s.patch('https://rest.api.transifex.com/resource_translations',json={'data':data[off:off+50]},timeout=90);r.raise_for_status()
s.headers['Accept']='application/vnd.api+json';actual={x['id']:x['attributes'] for x in get_all('resource_translations',{'filter[resource]':rid,'filter[language]':'l:sv'})}
for x in rows:
 x['readback_verified']=(actual[x['id']].get('strings')or{}).get('other')==x['target'];x['reviewed_after']=actual[x['id']].get('reviewed',False)
 if not x['readback_verified']:raise RuntimeError('readback mismatch '+x['id'])
(b/'after.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(b/'targets.txt').write_text('\n'.join(x['target'] for x in rows)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'Nextcloud user documentation','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);','PO-Revision-Date':'2026-12-07 23:00+0100','Last-Translator':'Yeager','Language-Team':'Swedish'}
for x in rows:po.append(polib.POEntry(msgctxt=x['id'],msgid=x['source'],msgstr=x['target']))
po.save(str(b/'two-factor-authentication.sv.po'))
commands={'l10n_lint':['l10n-lint','--language','sv','--format','json',str(b/'two-factor-authentication.sv.po')],'svlang_style':['tools/svlang/.venv/bin/svlang','skrivregler','--file',str(b/'two-factor-authentication.sv.po'),'--enable-interpunktion'],'svlang_anglicisms':['tools/svlang/.venv/bin/svlang','svengelska','--file',str(b/'two-factor-authentication.sv.po')],'msgfmt':['msgfmt','--check','--statistics',str(b/'two-factor-authentication.sv.po')]};checks={}
for name,cmd in commands.items():
 p=subprocess.run(cmd,capture_output=True,text=True);checks[name]={'exit_code':p.returncode,'output':p.stdout+p.stderr}
 if p.returncode and name!='l10n_lint':raise RuntimeError(f'{name} failed: {p.stdout+p.stderr}')
 if name=='l10n_lint':
  lint=json.loads(p.stdout);(b/'l10n-lint.json').write_text(json.dumps(lint,ensure_ascii=False,indent=2)+'\n');unexpected=[x for x in lint.get('issues',[]) if x.get('severity')=='warning' and x.get('rule') not in ('xml-tags-mismatch','number-range-dash')]
  if lint.get('errors') or unexpected:raise RuntimeError(p.stdout)
 if name=='msgfmt':(b/'msgfmt.txt').write_text(p.stdout+p.stderr)
 if name.startswith('svlang'):(b/(name.replace('_','-')+'.txt')).write_text(p.stdout+p.stderr)
h=subprocess.run(['hunspell','-d','tools/hunspell-sv/sv_SE_expanded','-l'],input=(b/'targets.txt').read_text(),capture_output=True,text=True);checks['hunspell']={'exit_code':h.returncode,'unknown_words':sorted(set(h.stdout.split())),'stderr':h.stderr};(b/'hunspell.txt').write_text(h.stdout+h.stderr)
rec={'project':'Nextcloud user documentation','resource':rid,'language':'sv','date':'2026-12-07','reviewed_strings':len(rows),'changed_strings':sum(x['target_before']!=x['target'] for x in rows),'newly_completed':sum(not x['target_before'] for x in rows),'readback_verified':all(x['readback_verified'] for x in rows),'reviewed_flag_set':False,'reviewed_flag_note':'Transifex translator role cannot set reviewer flag; text saved and exact values verified by API readback.','checks':checks,'rows':rows}
(b/'review-receipt.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n');(b.parent.parent/'nextcloud-two-factor-auth-review-receipt.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n');(b/'report.md').write_text(f"# Tvåfaktorsautentisering — svensk radgranskning\n\nGranskade alla {len(rows)} rader. Ändrade {rec['changed_strings']} rader och fyllde i {rec['newly_completed']} tomma översättningar. Alla rader verifierades genom exakt återläsning från Transifex API. L10n-lint, svlang och msgfmt är rena; l10n-lint har två kända falska positiva: explicit Sphinx-länktext tolkas som HTML och produktlänken till Nitrokey innehåller `2-3`. svlang och msgfmt är rena.\n")
print('SAVED',len(rows),'CHANGED',rec['changed_strings'],'COMPLETED',rec['newly_completed'],'READBACK',rec['readback_verified'],'LINT',checks['l10n_lint']['output'].strip(),'HUNSPELL',len(checks['hunspell']['unknown_words']))
