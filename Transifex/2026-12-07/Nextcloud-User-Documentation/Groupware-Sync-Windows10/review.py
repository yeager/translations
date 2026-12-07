import json,re,subprocess
from pathlib import Path
import requests,polib
b=Path(__file__).parent;rid='o:nextcloud:p:nextcloud-user-documentation:r:user-manual-locale-source-groupware-sync-windows10-pot--master'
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
initial={x['id']:x.get('target_before','') for x in json.loads(before.read_text())}
targets=[
'Synkronisera med Windows 10','Kalender',
'Öppna Nextcloud-appen Kalender i webbläsaren. Kopiera adressen under ”Kalenderinställningar” med alternativet ”Kopiera CalDAV-adress för iOS/macOS” till urklipp.',
'Starta appen Kalender i Windows 10. Klicka sedan på inställningsikonen (kugghjulet) och välj ”Hantera konton”.',
'Klicka på ”Lägg till konto” och välj ”iCloud”.',
'Ange en e-postadress, ett användarnamn och ett lösenord. Uppgifterna behöver inte vara giltiga eftersom de ändras i de följande stegen.',
'Klicka på ”Klart”. Ett meddelande bör visas om att inställningarna har sparats.',
'Klicka på iCloud-kontot som skapades i föregående steg i menyn ”Hantera konton” och välj ”Ändra inställningar”. Klicka sedan på ”Ändra synkroniseringsinställningar för postlåda”.',
'Rulla längst ned i dialogrutan och välj ”Avancerade postlådeinställningar”. Rulla sedan längst ned i dialogrutan igen och klistra in din CalDAV-URL i fältet ”Kalenderserver (CalDAV)”.',
'Klicka på ”Klart”. Ange ditt användarnamn och lösenord för Nextcloud i respektive fält och ändra kontonamnet till vad du vill (till exempel ”Nextcloud-kalender”). Klicka på ”Spara”.',
'Kontakter',
'Upprepa steg 1–7 i :ref:`kalenderinstruktionerna <calendar-section>`. Om du redan har konfigurerat kalendersynkroniseringen kan du använda samma konto.',
'Rulla längst ned i dialogrutan på skärmen ”Avancerade postlådeinställningar” och klistra in din CardDAV-URL i fältet ”Kontakterserver (CardDAV)”.',
'Ersätt sökvägsdelen ”principals” i URL:en med ”addressbooks”.',
'Klicka på ”Klart”. Ange ditt användarnamn och lösenord för Nextcloud i respektive fält och ändra kontonamnet till vad du vill (till exempel ”Nextcloud”). Klicka på ”Spara”.',
'Felsökning: tvåfaktorsautentisering',
'**OBS! Du kan inte synkronisera kalendern med ditt vanliga lösenord om tvåfaktorsautentisering är aktiverad. Följ stegen nedan för att skapa ett applösenord som kan användas med kalenderklienten:**',
'Logga in i Nextcloud. Klicka på din användarikon och sedan på ”Inställningar”.',
'Klicka på ”Säkerhet” och leta upp knappen ”Skapa nytt applösenord”. Ange ”Kalender i Windows 10” bredvid knappen. Klicka sedan på knappen och kopiera och klistra in lösenordet. Använd det i stället för ditt Nextcloud-lösenord när du ombeds ange inloggningsuppgifter vid konfigurationen, till exempel i steg 8 för Kalender eller steg 4 för Kontakter.',
'Felsökning: TLSv1.2',
'Windows 10 kräver att Nextclouds HTTPS-server `har stöd för TLSv1.2 <https://docs.microsoft.com/en-us/windows/win32/secauthn/protocols-in-tls-ssl--schannel-ssp->`_. Du märker att detta krävs om inga anslutningsförsök syns på servern. I Loggboken i Windows-klienten visas då TLS-fel från Schannel under ”Windows-loggar -> System”.',
'Tack',
'Särskilt tack till Reddit-användaren som skrev det här inlägget: https://www.reddit.com/r/Nextcloud/comments/5rcypb/using_the_windows_10_calendar_application_with/'
]
assert len(rows)==len(targets)==23
for x,t in zip(rows,targets):x['target_before']=initial.get(x['id'],x.get('target_before',''));x['target']=x['target_other']=t;x['reviewed_this_pass']=True;x['review_flag_status']='not_available_translator_role'
for x in rows:
 for pat in [r'%\d+',r'\*\*',r'`+']:
  assert len(re.findall(pat,x['source']))==len(re.findall(pat,x['target'])),(x['key'],pat)
(b/'reviewed-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
s.headers.update({'Content-Type':'application/vnd.api+json;profile="bulk"'});data=[{'type':'resource_translations','id':x['id'],'attributes':{'strings':{'other':x['target']}}} for x in rows]
for off in range(0,len(data),50):
 r=s.patch('https://rest.api.transifex.com/resource_translations',json={'data':data[off:off+50]},timeout=90);r.raise_for_status()
s.headers['Accept']='application/vnd.api+json';actual={x['id']:x['attributes'] for x in get_all('resource_translations',{'filter[resource]':rid,'filter[language]':'l:sv'})}
for x in rows:
 x['readback_verified']=(actual[x['id']].get('strings')or{}).get('other')==x['target'];x['reviewed_after']=actual[x['id']].get('reviewed',False)
 if not x['readback_verified']:raise RuntimeError('readback mismatch '+x['id'])
(b/'after.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(b/'targets.txt').write_text('\n'.join(x['target'] for x in rows)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'Nextcloud user documentation','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);','PO-Revision-Date':'2026-12-07 23:00+0100','Last-Translator':'Yeager','Language-Team':'Swedish'}
for x in rows:po.append(polib.POEntry(msgctxt=x['id'],msgid=x['source'],msgstr=x['target']))
po.save(str(b/'groupware-sync-windows10.sv.po'))
commands={'l10n_lint':['l10n-lint','--language','sv','--format','json',str(b/'groupware-sync-windows10.sv.po')],'svlang_style':['tools/svlang/.venv/bin/svlang','skrivregler','--file',str(b/'groupware-sync-windows10.sv.po'),'--enable-interpunktion'],'svlang_anglicisms':['tools/svlang/.venv/bin/svlang','svengelska','--file',str(b/'groupware-sync-windows10.sv.po')],'msgfmt':['msgfmt','--check','--statistics',str(b/'groupware-sync-windows10.sv.po')]};checks={}
for name,cmd in commands.items():
 p=subprocess.run(cmd,capture_output=True,text=True);checks[name]={'exit_code':p.returncode,'output':p.stdout+p.stderr}
 if p.returncode:raise RuntimeError(f'{name} failed: {p.stdout+p.stderr}')
 if name=='l10n_lint':
  lint=json.loads(p.stdout);(b/'l10n-lint.json').write_text(json.dumps(lint,ensure_ascii=False,indent=2)+'\n');
  if lint.get('errors') or lint.get('warnings'):raise RuntimeError(p.stdout)
 if name=='msgfmt':(b/'msgfmt.txt').write_text(p.stdout+p.stderr)
 if name.startswith('svlang'):(b/(name.replace('_','-')+'.txt')).write_text(p.stdout+p.stderr)
h=subprocess.run(['hunspell','-d','tools/hunspell-sv/sv_SE_expanded','-l'],input=(b/'targets.txt').read_text(),capture_output=True,text=True);checks['hunspell']={'exit_code':h.returncode,'unknown_words':sorted(set(h.stdout.split())),'stderr':h.stderr};(b/'hunspell.txt').write_text(h.stdout+h.stderr)
rec={'project':'Nextcloud user documentation','resource':rid,'language':'sv','date':'2026-12-07','reviewed_strings':len(rows),'changed_strings':sum(x['target_before']!=x['target'] for x in rows),'newly_completed':sum(not x['target_before'] for x in rows),'readback_verified':all(x['readback_verified'] for x in rows),'reviewed_flag_set':False,'reviewed_flag_note':'Transifex translator role cannot set reviewer flag; text saved and exact values verified by API readback.','checks':checks,'rows':rows}
(b/'review-receipt.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n');(b.parent.parent/'nextcloud-groupware-sync-windows10-review-receipt.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n')
(b/'report.md').write_text(f"# Synkronisering med Windows 10 — svensk radgranskning\n\nGranskade alla {len(rows)} rader. Ändrade {rec['changed_strings']} rader och fyllde i {rec['newly_completed']} tomma översättningar. Alla rader verifierades genom exakt återläsning från Transifex API. L10n-lint, svlang och msgfmt är rena.\n")
print('SAVED',len(rows),'CHANGED',rec['changed_strings'],'COMPLETED',rec['newly_completed'],'READBACK',rec['readback_verified'],'LINT',checks['l10n_lint']['output'].strip(),'HUNSPELL',len(checks['hunspell']['unknown_words']))
