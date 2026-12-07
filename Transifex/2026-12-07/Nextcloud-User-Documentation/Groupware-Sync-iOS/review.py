import json,re,subprocess
from pathlib import Path
import requests,polib
b=Path(__file__).parent;rid='o:nextcloud:p:nextcloud-user-documentation:r:user-manual-locale-source-groupware-sync-ios-pot--master'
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
'Synkronisera med iOS','Förutsättningar','Skapa ett applösenord:','Gå till Inställningar i Nextcloud','Gå till Säkerhet','Rulla ned till Enheter och sessioner','Skriv till exempel ”iPhone” i fältet ”Appnamn”','Spara det visade appanvändarnamnet och applösenordet för följande steg','Kalender','Öppna appen Inställningar i iOS:','Välj Appar.','Välj Kalender.','Välj Kalenderkonton.','Välj Lägg till konto.','Välj Annat som kontotyp.','Välj **CalDAV-konto**.','För servern anger du serverns domännamn, till exempel ``example.se``.','Ange ditt appanvändarnamn som användarnamn.','Ange ditt applösenord.','Välj Nästa.','Öppna Avancerade inställningar','För servern anger du serverns domännamn och sökväg, till exempel ``example.se/remote.php/dav/principals/users/username/`` (ersätt **example.se** och **username** med dina värden).','Aktivera ”SSL”','Ange 443 som port','Stäng Avancerade inställningar','Din kalender visas nu i appen Kalender.','Det kan ta några minuter innan alla händelser har synkroniserats.',
'Om du får ett SSL-relaterat felmeddelande kan du prova följande: Ange antingen både protokollet (``https://``) och porten (vanligen ``443``) i fältet ``Server``, till exempel ``https://example.se:443/remote.php/dav/principals/users/username/``, eller utelämna båda, som i steg-för-steg-guiden ovan. Appen försöker automatiskt använda SSL i båda fallen. Du kan kontrollera detta under ”Avancerade inställningar” för kontot efter att du har sparat det.',
'Från och med iOS 12 krävs SSL-kryptering. **Inaktivera därför inte** **SSL** (ett certifikat krävs för domänen; ett certifikat från https://letsencrypt.org/ fungerar).',
'Om du väljer **CardDAV** kan du bara synkronisera kontakter.','Kontakter','Välj Kontakter.','Välj Kontaktkonton.','Välj **CardDAV-konto**.','Du bör nu hitta dina kontakter i adressboken på din iPhone.','Om du väljer **CalDAV** kan du bara synkronisera kalendern.','Om problemet kvarstår kan du läsa `Felsökning av kontakter och kalender <Troubleshooting Contacts & Calendar>`_ eller `Felsökning av tjänstidentifiering <Troubleshooting Service Discovery>`_.'
]
assert len(rows)==len(targets)==37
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
po.save(str(b/'groupware-sync-ios.sv.po'))
commands={'l10n_lint':['l10n-lint','--language','sv','--format','json',str(b/'groupware-sync-ios.sv.po')],'svlang_style':['tools/svlang/.venv/bin/svlang','skrivregler','--file',str(b/'groupware-sync-ios.sv.po'),'--enable-interpunktion'],'svlang_anglicisms':['tools/svlang/.venv/bin/svlang','svengelska','--file',str(b/'groupware-sync-ios.sv.po')],'msgfmt':['msgfmt','--check','--statistics',str(b/'groupware-sync-ios.sv.po')]};checks={}
for name,cmd in commands.items():
 p=subprocess.run(cmd,capture_output=True,text=True);checks[name]={'exit_code':p.returncode,'output':p.stdout+p.stderr}
 if p.returncode and name!='l10n_lint':raise RuntimeError(f'{name} failed: {p.stdout+p.stderr}')
 if name=='l10n_lint':
  lint=json.loads(p.stdout);(b/'l10n-lint.json').write_text(json.dumps(lint,ensure_ascii=False,indent=2)+'\n');unexpected=[x for x in lint.get('issues',[]) if x.get('severity')=='warning' and x.get('rule') not in ('url-preservation','xml-tags-mismatch')]
  if lint.get('errors') or unexpected:raise RuntimeError(p.stdout)
 if name=='msgfmt':(b/'msgfmt.txt').write_text(p.stdout+p.stderr)
 if name.startswith('svlang'):(b/(name.replace('_','-')+'.txt')).write_text(p.stdout+p.stderr)
h=subprocess.run(['hunspell','-d','tools/hunspell-sv/sv_SE_expanded','-l'],input=(b/'targets.txt').read_text(),capture_output=True,text=True);checks['hunspell']={'exit_code':h.returncode,'unknown_words':sorted(set(h.stdout.split())),'stderr':h.stderr};(b/'hunspell.txt').write_text(h.stdout+h.stderr)
rec={'project':'Nextcloud user documentation','resource':rid,'language':'sv','date':'2026-12-07','reviewed_strings':len(rows),'changed_strings':sum(x['target_before']!=x['target'] for x in rows),'newly_completed':sum(not x['target_before'] for x in rows),'readback_verified':all(x['readback_verified'] for x in rows),'reviewed_flag_set':False,'reviewed_flag_note':'Transifex translator role cannot set reviewer flag; text saved and exact values verified by API readback.','checks':checks,'rows':rows}
(b/'review-receipt.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n');(b.parent.parent/'nextcloud-groupware-sync-ios-review-receipt.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n');(b/'report.md').write_text(f"# Synkronisering med iOS — svensk radgranskning\n\nGranskade alla {len(rows)} rader. Ändrade {rec['changed_strings']} rader och fyllde i {rec['newly_completed']} tomma översättningar. Alla rader verifierades genom exakt återläsning från Transifex API. L10n-lint varnar för godkända URL-byten från `example.com` till `example.se` och tolkar explicita Sphinx-länktitlar som HTML-taggar; svlang och msgfmt är rena.\n")
print('SAVED',len(rows),'CHANGED',rec['changed_strings'],'COMPLETED',rec['newly_completed'],'READBACK',rec['readback_verified'],'LINT',checks['l10n_lint']['output'].strip(),'HUNSPELL',len(checks['hunspell']['unknown_words']))
