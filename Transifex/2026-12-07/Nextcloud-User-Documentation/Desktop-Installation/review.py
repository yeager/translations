import json,re,subprocess
from pathlib import Path
import requests,polib
b=Path(__file__).parent;rid='o:nextcloud:p:nextcloud-user-documentation:r:547503ed94efdd87c3ca127139a0ec2f'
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
'Installation','Hämta',
'Du kan hämta den senaste versionen av Nextclouds synkroniseringsklient för datorn från `Nextclouds hämtningssida`_. Klienter finns för Linux, macOS och Microsoft Windows.',
'Du hittar också länkar till källkodsarkiv och äldre versioner på hämtningssidan.',
'Serverversioner som stöds',
'Varje version av skrivbordsklienten stöder de tre senaste stabila huvudversionerna av Nextcloud-servern när klientversionen släpps. Se `utgivningsschemat för Nextcloud Server`_ för information om vilka huvudversioner som stöds.',
'Systemkrav','Windows 10 eller senare (endast 64-bitarsversioner)','macOS 12.0 eller senare (endast 64-bitarsversioner)',
'Linux (Ubuntu 24.04, openSUSE 15.5, Alma 8 eller liknande; endast 64-bitarsversioner)',
'För Linux-distributioner stöder vi, om det är tekniskt möjligt, de aktuella LTS-versionerna. För BSD ger vi stöd om det är tekniskt möjligt, men vi testar inte systemen.',
'Citrix stöds inte.',
'Vi gör vårt bästa för att hjälpa Citrix-användare med frågor som rör skrivbordsklienten.',
'Vi åtgärdar problem som också kan återskapas på de system som stöds officiellt.',
'Allt annat ligger utanför vårt ansvarsområde.',
'Installera på macOS och Windows',
'Installationen på macOS och Windows går till som för andra program: hämta programmet och dubbelklicka sedan på det för att starta installationen. Följ därefter installationsguiden. När skrivbordsklienten är installerad och konfigurerad uppdateras den automatiskt. Mer information finns i :doc:`automatisk uppdatering <autoupdate>`.',
'Information om installationsalternativ för administratörer – till exempel avancerad konfiguration av Windows MSI, konfigurering av konton utan användarinteraktion och förinställning av installationsguiden via kommandoraden – finns i kapitlet om distribution och konfiguration av skrivbordsklienten i administratörshandboken.',
'Installera på Linux',
'För Linux tillhandahåller Nextcloud officiellt skrivbordsklienten som en AppImage-fil på `Nextclouds hämtningssida`_.',
'Vissa Linux-distributioner erbjuder också Nextclouds skrivbordsklient via sina pakethanterare. Dessa paket underhålls av distributionen eller gemenskapen, inte av Nextcloud. Om du föredrar en paketbaserad installation läser du distributionens dokumentation.',
'Linux-användare måste också ha en lösenordshanterare aktiverad, till exempel GNOME Keyring eller KWallet, så att skrivbordsklienten kan logga in automatiskt.',
'Första konfigurationen',
'När installationen är klar öppnas konfigurationsguiden. Ange adressen du använder för att öppna Nextcloud-servern i en webbläsare och klicka sedan på **Logga in**.',
'Fält för serveradress och knappen Logga in i skrivbordsklientens konfigurationsguide',
'Mer information om de återstående stegen i guiden, inklusive auktorisering i webbläsaren och synkroniseringsalternativ, finns i :ref:`lägga till ett konto <desktop-add-account>`.'
]
assert len(rows)==len(targets)==26
for x,t in zip(rows,targets):x['target_before']=initial.get(x['id'],'');x['target']=x['target_other']=t;x['reviewed_this_pass']=True;x['review_flag_status']='not_available_translator_role'
for x in rows:
 for pat in [r'%\d+',r'\*\*',r'`+']:
  assert len(re.findall(pat,x['source']))==len(re.findall(pat,x['target'])),(x['key'],pat)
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
po.save(str(b/'desktop-installation.sv.po'))
commands={'l10n_lint':['l10n-lint','--language','sv','--format','json',str(b/'desktop-installation.sv.po')],'svlang_style':['tools/svlang/.venv/bin/svlang','skrivregler','--file',str(b/'desktop-installation.sv.po'),'--enable-interpunktion'],'svlang_anglicisms':['tools/svlang/.venv/bin/svlang','svengelska','--file',str(b/'desktop-installation.sv.po')],'msgfmt':['msgfmt','--check','--statistics',str(b/'desktop-installation.sv.po')]};checks={}
for name,cmd in commands.items():
 p=subprocess.run(cmd,capture_output=True,text=True);checks[name]={'exit_code':p.returncode,'output':p.stdout+p.stderr}
 if p.returncode and name!='l10n_lint':raise RuntimeError(f'{name} failed: {p.stdout+p.stderr}')
 if name=='l10n_lint':
  lint=json.loads(p.stdout);(b/'l10n-lint.json').write_text(json.dumps(lint,ensure_ascii=False,indent=2)+'\n');
  allowed={'decimal-separator','xml-tags-mismatch'}
  unexpected=[x for x in lint.get('issues',[]) if x.get('severity')=='warning' and x.get('rule') not in allowed]
  if lint.get('errors') or unexpected:raise RuntimeError(p.stdout)
 if name=='msgfmt':(b/'msgfmt.txt').write_text(p.stdout+p.stderr)
 if name.startswith('svlang'):(b/(name.replace('_','-')+'.txt')).write_text(p.stdout+p.stderr)
h=subprocess.run(['hunspell','-d','tools/hunspell-sv/sv_SE_expanded','-l'],input=(b/'targets.txt').read_text(),capture_output=True,text=True);checks['hunspell']={'exit_code':h.returncode,'unknown_words':sorted(set(h.stdout.split())),'stderr':h.stderr};(b/'hunspell.txt').write_text(h.stdout+h.stderr)
rec={'project':'Nextcloud user documentation','resource':rid,'language':'sv','date':'2026-12-07','reviewed_strings':len(rows),'changed_strings':sum(x['target_before']!=x['target'] for x in rows),'newly_completed':sum(not x['target_before'] for x in rows),'readback_verified':all(x['readback_verified'] for x in rows),'reviewed_flag_set':False,'reviewed_flag_note':'Transifex translator role cannot set reviewer flag; text saved and exact values verified by API readback.','checks':checks,'rows':rows}
(b/'review-receipt.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n');(b.parent.parent/'nextcloud-desktop-installation-review-receipt.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n');(b/'report.md').write_text(f"# Installation av skrivbordsklienten — svensk radgranskning\n\nGranskade alla {len(rows)} rader. Ändrade {rec['changed_strings']} rader och fyllde i {rec['newly_completed']} tomma översättningar. Alla rader verifierades genom exakt återläsning från Transifex API. L10n-lint har två kända regelträffar: macOS-versionen `12.0` bevaras som versionsnummer och `:doc:`-länken har en uttrycklig Sphinx-etikett som l10n-lint tolkar som HTML. Inga andra varningar hittades; svlang och msgfmt är rena.\n")
print('SAVED',len(rows),'CHANGED',rec['changed_strings'],'COMPLETED',rec['newly_completed'],'READBACK',rec['readback_verified'],'LINT',checks['l10n_lint']['output'].strip(),'HUNSPELL',len(checks['hunspell']['unknown_words']))
