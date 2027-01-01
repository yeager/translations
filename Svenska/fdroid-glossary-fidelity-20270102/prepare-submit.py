from pathlib import Path
import sys,time,json,xml.etree.ElementTree as ET
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE,download
changes={
'Clean Insights':('Rena insikter','Clean Insights'),
'anti-feature':('anti-funktion','antifunktion'),
'AntiFeatures':('Anti-Funktioner','Antifunktioner'),
'Tracking<a name="Tracking" />':('Spårning<a name="Spårning" />','Spårning<a name="Tracking" />'),
'client application':('klient-applikation','klientprogram'),
'Unverified':('Overifierad','Ej verifierad'),
}
ns='{http://www.w3.org/XML/1998/namespace}'
def pairs(raw):
 root=ET.fromstring(raw)
 return [{x.get(ns+'lang'):x.findtext('.//term') or '' for x in e.findall('langSet')} for e in root.findall('.//termEntry')]
raw=download('f-droid','glossary-f-droid')
original=raw.decode()
records=pairs(raw)
for src,(before,after) in changes.items():
 found=[v for v in records if v.get('en')==src]
 assert len(found)==1 and found[0].get('sv') in (before,after),src
 from xml.sax.saxutils import escape
 old='<langSet xml:lang="sv"><tig><term>'+escape(before)+'</term></tig></langSet>'
 new='<langSet xml:lang="sv"><tig><term>'+escape(after)+'</term></tig></langSet>'
 # Restrict replacement to the matching termEntry.
 import re
 pat=r'<termEntry>.*?</termEntry>'
 hits=[m for m in re.finditer(pat,original,re.S) if '<term>'+escape(src)+'</term>' in m.group()]
 assert len(hits)==1,src
 m=hits[0];block=m.group()
 if found[0]['sv']==after:continue
 assert old in block,src
 original=original[:m.start()]+block.replace(old,new,1)+original[m.end():]
candidate=original.encode()
assert all(any(r.get('en')==s and r.get('sv')==v[1] for r in pairs(candidate)) for s,v in changes.items())
(p/'glossary-candidate.tbx').write_bytes(candidate)
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
if '--submit' not in sys.argv:print('Prepared',len(changes));raise SystemExit
cool=p.parent/'peach-submission-staging-20261230/cooldown.json'
if cool.exists() and json.loads(cool.read_text())['until']>time.time():raise SystemExit('Weblate cooldown active')
time.sleep(2)
r=session.post(BASE+'/api/translations/f-droid/glossary-f-droid/sv/file/',data={'method':'translate','conflicts':'replace-translated'},files={'file':('sv.tbx',candidate,'application/xml')},timeout=120)
if r.status_code==429:
 cool.write_text(json.dumps({'until':time.time()+int(r.headers.get('Retry-After','3600'))})+'\n');raise SystemExit('Rate limited; cooldown recorded')
r.raise_for_status()
j=r.json();task=j.get('task_url')
if task:
 assert task.startswith(BASE+'/api/tasks/')
 for _ in range(40):
  time.sleep(3);q=session.get(task,timeout=60);q.raise_for_status()
  if q.json().get('completed'):break
 else:raise SystemExit('Pending task; do not resubmit')
time.sleep(2)
back=pairs(download('f-droid','glossary-f-droid'))
result={s:any(x.get('en')==s and x.get('sv')==v[1] for x in back) for s,v in changes.items()}
(p/'readback.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print('Verified',sum(result.values()),'of',len(result))
