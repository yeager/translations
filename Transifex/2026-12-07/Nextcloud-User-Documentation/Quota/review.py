import json,re,subprocess
from pathlib import Path
import requests,polib
b=Path(__file__).parent;rid='o:nextcloud:p:nextcloud-user-documentation:r:user-manual-locale-source-files-quota-pot--master'
token=next(line.split('=',1)[1].strip() for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='));s=requests.Session();s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'})
def get_all(path,params):
 url='https://rest.api.transifex.com/'+path;out=[]
 while url:
  r=s.get(url,params=params,timeout=60);r.raise_for_status();d=r.json();out+=d['data'];url=d.get('links',{}).get('next');params=None
 return out
ss=get_all('resource_strings',{'filter[resource]':rid});sm={x['id']:x for x in ss};tt=get_all('resource_translations',{'filter[resource]':rid,'filter[language]':'l:sv'});rows=[]
for t in tt:
 a=sm[t['relationships']['resource_string']['data']['id']]['attributes'];v=t['attributes'];rows.append({'id':t['id'],'resource':rid,'key':a.get('key'),'source':(a.get('strings')or{}).get('other',''),'target_before':(v.get('strings')or{}).get('other',''),'reviewed_before':v.get('reviewed',False),'context':a.get('context'),'comment':a.get('developer_comment')})
(b/'before.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
targets=[
'Lagringskvot',
'Din Nextcloud-administratör kan ange en lagringskvot för ditt konto. Öppna sidan Personliga inställningar för att se din kvot och hur mycket lagringsutrymme du har använt.',
'Indikator för lagringskvot på sidan Personligt',
'Det kan vara bra att känna till hur kvoten beräknas.',
'Metadata som miniatyrbilder, temporära filer, cachefiler och krypteringsnycklar kan ta upp diskutrymme utan att räknas in i användarkvoten. Vissa appar lagrar data i databasen, till exempel apparna Kalender och Kontakter. Dessa data ingår inte i filernas lagringskvot.',
'När andra användare delar filer med dig räknas de delade filerna normalt mot den ursprungliga ägarens kvot. När du delar en mapp och låter andra användare eller grupper överföra eller redigera filer i den räknas filerna mot din kvot. När du delar vidare filer som delats med dig fortsätter de normalt att räknas mot den ursprungliga ägarens kvot.',
'Krypterade filer kan ta upp mer fysiskt lagringsutrymme än okrypterade filer. Kvoten beräknas utifrån filstorleken som rapporteras av Nextclouds lagringslager.',
'När appen Versions är aktiverad hanteras äldre filversioner separat från den vanliga lagringskvoten, enligt appens regler för bevarande och lagring.',
'Om du skapar en offentlig delning via en URL och tillåter överföringar räknas de uppladdade filerna mot din kvot.',
'Borttagna filer och papperskorgen',
'Filer och mappar i papperskorgen räknas inte mot din vanliga lagringskvot. Papperskorgen har dock en egen lagringsgräns.',
'För konton med en kvot beräknas papperskorgens standardutrymme som 50 % av kontots återstående kvotutrymme. Beräkningen görs efter att kontots aktiva filer har räknats med; det är alltså inte 50 % av den totala kvoten.',
'För konton utan kvot beräknas papperskorgens standardgräns i stället utifrån tillgängligt utrymme i filsystemet. En administratör kan ange en global storlek eller en storlek per konto för papperskorgen, som ersätter det beräknade standardvärdet.',
'Mer information finns i avsnittet `Borttagna filer i administratörshandboken <https://docs.nextcloud.com/server/latest/admin_manual/configuration_files/trashbin_configuration.html>`_.'
]
assert len(rows)==len(targets)==14
for x,t in zip(rows,targets):x['target']=x['target_other']=t;x['reviewed_this_pass']=True;x['review_flag_status']='not_available_translator_role'
for x in rows:
 for pat in [r'%\d+',r'\*\*',r'`+']:
  assert len(re.findall(pat,x['source']))==len(re.findall(pat,x['target'])),(x['key'],pat)
(b/'reviewed-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
# Save all translations and verify exact values with API readback.
s.headers.update({'Content-Type':'application/vnd.api+json;profile="bulk"'})
data=[{'type':'resource_translations','id':x['id'],'attributes':{'strings':{'other':x['target']}}} for x in rows]
for off in range(0,len(data),50):
 r=s.patch('https://rest.api.transifex.com/resource_translations',json={'data':data[off:off+50]},timeout=90);r.raise_for_status()
s.headers['Accept']='application/vnd.api+json';actual={x['id']:x['attributes'] for x in get_all('resource_translations',{'filter[resource]':rid,'filter[language]':'l:sv'})}
for x in rows:
 x['readback_verified']=(actual[x['id']].get('strings')or{}).get('other')==x['target'];x['reviewed_after']=actual[x['id']].get('reviewed',False)
 if not x['readback_verified']:raise RuntimeError('readback mismatch '+x['id'])
(b/'after.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(b/'targets.txt').write_text('\n'.join(x['target'] for x in rows)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'Nextcloud user documentation','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);','PO-Revision-Date':'2026-12-07 23:00+0100','Last-Translator':'Yeager','Language-Team':'Swedish'}
for x in rows:po.append(polib.POEntry(msgctxt=x['id'],msgid=x['source'],msgstr=x['target']))
po.save(str(b/'quota.sv.po'))
commands={'l10n_lint':['l10n-lint','--language','sv','--format','json',str(b/'quota.sv.po')],'svlang_style':['tools/svlang/.venv/bin/svlang','skrivregler','--file',str(b/'quota.sv.po'),'--enable-interpunktion'],'svlang_anglicisms':['tools/svlang/.venv/bin/svlang','svengelska','--file',str(b/'quota.sv.po')],'msgfmt':['msgfmt','--check','--statistics',str(b/'quota.sv.po')]};checks={}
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
(b/'review-receipt.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n');(b.parent.parent/'nextcloud-quota-review-receipt.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n')
(b/'report.md').write_text(f"# Nextclouds lagringskvot — svensk radgranskning\n\nGranskade alla {len(rows)} rader. Ändrade {rec['changed_strings']} rader och fyllde i {rec['newly_completed']} tomma översättningar. Alla rader verifierades genom exakt återläsning från Transifex API. L10n-lint, svlang och msgfmt är rena.\n")
print('SAVED',len(rows),'CHANGED',rec['changed_strings'],'COMPLETED',rec['newly_completed'],'READBACK',rec['readback_verified'],'LINT',checks['l10n_lint']['output'].strip(),'HUNSPELL',len(checks['hunspell']['unknown_words']))
