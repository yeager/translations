import json,re,subprocess
from pathlib import Path
import requests,polib
b=Path(__file__).parent;rid='o:nextcloud:p:nextcloud-user-documentation:r:user-manual-locale-source-files-deleted-file-management-pot--master'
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
'Borttagna filer',
'När du tar bort en fil eller mapp i Nextcloud flyttas den vanligtvis till papperskorgen i stället för att raderas direkt. Därifrån kan du återställa den senare.',
'Objekt i papperskorgen raderas permanent i något av följande fall:',
'Du väljer manuellt *Radera permanent*.',
'Appen Borttagna filer tar bort objektet enligt den konfigurerade lagringspolicyn.',
'Den effektiva storleksgränsen för papperskorgen överskrids och objektet kan tas bort för att frigöra utrymme.',
'Hitta borttagna filer genom att välja **Borttagna filer** i filområdet i Nextclouds webbgränssnitt. Där kan du återställa objekt, hämta dem till enheten eller radera dem permanent.',
'När du återställer ett objekt försöker Nextcloud vanligtvis lägga tillbaka det på den ursprungliga platsen. Om platsen inte längre finns eller inte går att skriva till återställs objektet till rotmappen i filområdet. Om ett objekt med samma namn redan finns får det återställda objektet ett unikt namn.',
'Om appen Versions är aktiverad flyttas versioner som hör till en borttagen fil till papperskorgen och återställs när filen återställs.',
'Kvoter',
'Filer och mappar i papperskorgen räknas inte mot din vanliga lagringskvot.',
'Mer information om hur lagringskvoter beräknas finns i :doc:`kvoter <quota>`.',
'När delade filer tas bort',
'Hur borttagna delade filer hanteras beror på vem som tar bort objektet och vem som äger det.',
'Till exempel delar Användare1 en mapp med namnet ``TheProject/`` med Användare2 och Användare3:',
'Användare2, som tar emot delningen, raderar en fil eller mapp med namnet ``Phase2`` i ``TheProject/``.',
'``TheProject/Phase2`` flyttas till papperskorgen hos ägaren Användare1. Om det är möjligt placeras även en kopia i papperskorgen hos Användare2. Objektet tas bort ur den delade mappen för Användare3, men Användare3 får ingen kopia i sin papperskorg.',
'Ägaren Användare1 raderar ``TheProject/Phase2``.',
'Objektet flyttas till papperskorgen hos Användare1 och tas bort ur den delade mappen för Användare2 och Användare3. De får inga kopior i sina papperskorgar.',
'Det exakta beteendet kan variera beroende på typen av delning och vilka behörigheter den ger. Beroende på behörigheterna kan andra användare kopiera, byta namn på, flytta eller dela vidare delade filer. Dessa åtgärder kan påverka vilket konto som äger de nya filerna och i vilken papperskorg ett borttaget objekt hamnar.',
'När en användare som tar emot en delning raderar ett objekt som ägs av någon annan flyttar Nextcloud objektet till ägarens papperskorg. I de flesta fall skapas även en kopia i papperskorgen hos användaren som raderade objektet. Detta görs efter bästa förmåga och kan inte garanteras.',
'Så hanterar appen Borttagna filer lagringsutrymmet',
'Appen Borttagna filer hanterar innehållet i papperskorgen enligt två regler som samverkar:',
'En lagringsgräns avgör hur mycket utrymme papperskorgen får använda.',
'En lagringspolicy avgör när borttagna objekt kan raderas permanent.',
'Lagringsgräns för papperskorgen',
'För konton med en lagringskvot är papperskorgens standardgräns högst 50 % av kontots återstående kvotutrymme. Beräkningen görs efter att kontots aktiva filer har räknats med; gränsen är alltså inte 50 % av den totala kvoten.',
'Till exempel beräknas papperskorgens standardutrymme från de återstående 2 GB om kvoten är 10 GB och de aktiva filerna använder 8 GB.',
'För konton utan lagringskvot beräknas standardgränsen i stället utifrån tillgängligt utrymme i filsystemet. Administratören kan åsidosätta båda standardvärdena genom att ange en global storlek eller en storlek per konto för papperskorgen.',
'När den effektiva gränsen för papperskorgen överskrids tar Nextcloud bort objekt som får raderas, med de äldsta först, tills gränsen inte längre överskrids.',
'Lagringstid och permanent radering',
'Som standard bevaras borttagna filer i minst 30 dagar. Därefter kan objekt som uppfyller villkoren raderas permanent när utrymme behövs; de raderas alltså inte nödvändigtvis direkt efter 30 dagar.',
'Administratören kan ange både kortaste och längsta lagringstid. Beroende på konfigurationen kan objekt raderas permanent efter en maxtid även om det inte råder platsbrist. Automatisk förfallohantering kan också inaktiveras.',
'Om en policy anger en minsta lagringstid kan ett objekt raderas för att frigöra utrymme först när den tiden har löpt ut. Utan en minsta lagringstid kan objekt raderas för att frigöra utrymme oavsett ålder. Objekt som har passerat den angivna maxtiden kan raderas permanent även om det inte råder platsbrist.',
'Inställningen heter ``trashbin_retention_obligation``. Mer information om tillgängliga värden och hur de samverkar med kvoter och papperskorgens storlek finns i avsnittet `Borttagna filer i administratörshandboken <https://docs.nextcloud.com/server/latest/admin_manual/configuration_files/trashbin_configuration.html>`_.',
'Appen Borttagna filer kan radera ett objekt permanent innan den maximala lagringstiden har löpt ut om den effektiva storleksgränsen för papperskorgen överskrids och objektets minsta lagringstid har löpt ut.'
]
assert len(rows)==len(targets)==36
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
po.save(str(b/'deleted-file-management.sv.po'))
commands={'l10n_lint':['l10n-lint','--language','sv','--format','json',str(b/'deleted-file-management.sv.po')],'svlang_style':['tools/svlang/.venv/bin/svlang','skrivregler','--file',str(b/'deleted-file-management.sv.po'),'--enable-interpunktion'],'svlang_anglicisms':['tools/svlang/.venv/bin/svlang','svengelska','--file',str(b/'deleted-file-management.sv.po')],'msgfmt':['msgfmt','--check','--statistics',str(b/'deleted-file-management.sv.po')]};checks={}
for name,cmd in commands.items():
 p=subprocess.run(cmd,capture_output=True,text=True);checks[name]={'exit_code':p.returncode,'output':p.stdout+p.stderr}
 if p.returncode and name!='l10n_lint':raise RuntimeError(f'{name} failed: {p.stdout+p.stderr}')
 if name=='l10n_lint':
  lint=json.loads(p.stdout);(b/'l10n-lint.json').write_text(json.dumps(lint,ensure_ascii=False,indent=2)+'\n');unexpected=[x for x in lint.get('issues',[]) if x.get('severity')=='warning' and x.get('rule') not in ('xml-tags-mismatch',)]
  if lint.get('errors') or unexpected:raise RuntimeError(p.stdout)
 if name=='msgfmt':(b/'msgfmt.txt').write_text(p.stdout+p.stderr)
 if name.startswith('svlang'):(b/(name.replace('_','-')+'.txt')).write_text(p.stdout+p.stderr)
h=subprocess.run(['hunspell','-d','tools/hunspell-sv/sv_SE_expanded','-l'],input=(b/'targets.txt').read_text(),capture_output=True,text=True);checks['hunspell']={'exit_code':h.returncode,'unknown_words':sorted(set(h.stdout.split())),'stderr':h.stderr};(b/'hunspell.txt').write_text(h.stdout+h.stderr)
rec={'project':'Nextcloud user documentation','resource':rid,'language':'sv','date':'2026-12-07','reviewed_strings':len(rows),'changed_strings':sum(x['target_before']!=x['target'] for x in rows),'newly_completed':sum(not x['target_before'] for x in rows),'readback_verified':all(x['readback_verified'] for x in rows),'reviewed_flag_set':False,'reviewed_flag_note':'Transifex translator role cannot set reviewer flag; text saved and exact values verified by API readback.','checks':checks,'rows':rows}
(b/'review-receipt.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n');(b.parent.parent/'nextcloud-deleted-file-management-review-receipt.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n');(b/'report.md').write_text(f"# Borttagna filer — svensk radgranskning\n\nGranskade alla {len(rows)} rader. Ändrade {rec['changed_strings']} rader och fyllde i {rec['newly_completed']} tomma översättningar. Alla rader verifierades genom exakt återläsning från Transifex API. L10n-lint, svlang och msgfmt är rena; explicit Sphinx-länktext kan flaggas som HTML av l10n-lint.\n")
print('SAVED',len(rows),'CHANGED',rec['changed_strings'],'COMPLETED',rec['newly_completed'],'READBACK',rec['readback_verified'],'LINT',checks['l10n_lint']['output'].strip(),'HUNSPELL',len(checks['hunspell']['unknown_words']))
