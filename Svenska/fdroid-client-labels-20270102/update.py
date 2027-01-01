import sys,json,time,xml.etree.ElementTree as ET
from pathlib import Path
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
url=BASE+'/api/translations/f-droid/f-droid/sv/file/'
r=session.get(url,timeout=60);r.raise_for_status()
s=r.content.decode('utf-8');root=ET.fromstring(s)
fixes={
 'repo_basic_auth_title':('Grundläggande aut','Grundläggande autentisering','Basic auth'),
 'pref_auto_app_updates_only_always':('Dagligen även på mobil-data','Dagligen även via mobildata','Daily even on mobile data'),
}
changes=[]
for key,(old,new,source) in fixes.items():
 el=root.find(f"./string[@name='{key}']")
 assert el is not None and el.text==old
 a=f'<string name="{key}">{old}</string>';b=f'<string name="{key}">{new}</string>'
 assert s.count(a)==1;s=s.replace(a,b)
 changes.append({'key':key,'source':source,'before':old,'after':new})
ET.fromstring(s)
(p/'candidate.xml').write_text(s)
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'focused.txt').write_text('\n'.join(x['after'] for x in changes)+'\n')
import polib
q=polib.POFile();q.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for x in changes:q.append(polib.POEntry(msgid=x['source'],msgstr=x['after']))
q.save(str(p/'focused.po'))
if '--submit' not in sys.argv:print('Prepared',len(changes));raise SystemExit
time.sleep(2)
r=session.post(url,data={'method':'translate','conflicts':'replace-translated'},files={'file':('strings.xml',s.encode(),'application/xml')},timeout=120)
r.raise_for_status()
task=r.json().get('task_url')
if task:
 assert task.startswith(BASE+'/api/tasks/')
 for _ in range(60):
  time.sleep(3);z=session.get(task,timeout=60);z.raise_for_status()
  if z.json().get('completed'):break
 else:raise SystemExit('Pending import')
time.sleep(2)
r=session.get(url,timeout=60);r.raise_for_status();back=ET.fromstring(r.content)
result={k:back.find(f"./string[@name='{k}']").text==v[1] for k,v in fixes.items()}
(p/'readback.json').write_text(json.dumps(result,indent=2)+'\n')
assert all(result.values()),result
print('Verified',len(result))
