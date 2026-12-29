from pathlib import Path
import requests,polib,json,subprocess,time,sys
from auth import token
root=Path(__file__).resolve().parent
out=root/'fdroid-changelog-review-20261229';out.mkdir(exist_ok=True)
s=requests.Session();s.headers['Authorization']='Token '+token()
url='https://hosted.weblate.org/api/translations/f-droid/client-changelog/sv/file/'
def fetch():
 u='https://hosted.weblate.org/api/translations/f-droid/client-changelog/sv/units/?page_size=100'
 rows=[]
 while u:
  r=s.get(u,timeout=90);r.raise_for_status()
  j=r.json();rows.extend(j['results']);u=j['next']
 return rows
units=fetch()
p=polib.POFile()
p.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
ids={}
for u in units:
 if len(u['source'])!=1 or len(u['target'])!=1:continue
 key=str(u['id'])
 ids[key]=u['id']
 p.append(polib.POEntry(msgctxt=key,msgid=u['source'][0],msgstr=u['target'][0]))
replacements={
'Batterimedveten bakgrundsdrift':'Batterisnål bakgrundsdrift',
'Stor översyn av kärn-Närliggande/Byt-rörsystem':'Stor omarbetning av den centrala funktionen för Närliggande/Swap',
'för att förbereda omskrivning av guts':'som förberedelse för en omskrivning av den interna logiken',
'fin lokalisering innebär grov lokalisering':'exakt position innebär behörighet till ungefärlig position',
'USB-OTG- och SD-kortrepositorier':'förråd på USB-OTG-enheter och SD-kort',
'Översyn av repo och speglingshantering, både UX och kod':'Omarbetad hantering av förråd och speglar, både i gränssnittet och i koden',
'hur repositorier representeras för användare':'hur förråd visas för användarna',
'Omskriven repo-uppdaterare':'Omskriven uppdaterare för förråd',
'Automatisk nedladdning från speglar':'Automatisk nedladdning från speglar',
}
audit=[];q=polib.POFile();q.metadata=p.metadata.copy()
for e in p:
 if e.obsolete:continue
 t=e.msgstr
 for a,b in replacements.items():t=t.replace(a,b)
 if t!=e.msgstr:
  audit.append(dict(source=e.msgid,context=e.msgctxt,before=e.msgstr,after=t))
  q.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t,flags=e.flags))
assert len(audit)>=6,len(audit)
q.save(str(out/'delta.po'))
(out/'audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
(out/'text.txt').write_text('\n'.join(x['after'] for x in audit))
codes={}
for name,cmd in {'msgfmt':['msgfmt','--check-format','-o','/dev/null',str(out/'delta.po')],'lint':['l10n-lint','--format','json',str(out/'delta.po')],'hunspell':['hunspell','-d','sv_SE','-l'],'svlang':['svlang','--json','check','--file',str(out/'text.txt')],'svengelska':['svlang','--json','svengelska','--file',str(out/'text.txt')]}.items():
 v=subprocess.run(cmd,input=(out/'text.txt').read_text() if name=='hunspell' else None,text=True,capture_output=True,timeout=90)
 (out/(name+'.out')).write_text(v.stdout);(out/(name+'.err')).write_text(v.stderr);codes[name]=v.returncode
assert codes['msgfmt']==0 and json.loads((out/'lint.out').read_text())['errors']==0,codes
print('Prepared',len(audit),codes,flush=True)
if '--submit' not in sys.argv:sys.exit()
fresh={str(u['id']):u for u in fetch()}
assert all(fresh[x['context']]['target']==[x['before']] for x in audit)
for x in audit:
 unit_id=ids[x['context']]
 r=s.patch(f'https://hosted.weblate.org/api/units/{unit_id}/',json={'target':[x['after']],'state':20},timeout=60)
 r.raise_for_status()
time.sleep(3)
after={str(u['id']):u for u in fetch()}
ok=all(after[x['context']]['target']==[x['after']] for x in audit)
(out/'verification.json').write_text(json.dumps(dict(verified=ok,count=len(audit),checks=codes),indent=2)+'\n')
assert ok
print('Verified',len(audit))
