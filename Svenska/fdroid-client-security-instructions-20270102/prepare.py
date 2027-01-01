from pathlib import Path
import sys,json,time
from lxml import etree
import polib
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import download,session,BASE
fixes={
 'menu_add_repo':('Nytt filförråd','Nytt förråd','New repository'),
 'repo_last_update_check':('Senaste kontrollen efter förrådsuppdateringar: %s','Senaste kontrollen av förrådsuppdateringar: %s','Last check for repo update: %s'),
 'auto_update_time':('Tidigast nästkommande uppdatering: %s','Nästa uppdatering sker tidigast: %s','Earliest next update: %s')
}
raw=download('f-droid','f-droid')
root=etree.fromstring(raw);changes=[]
for key,(before,after,source) in fixes.items():
 node=root.xpath('./string[@name=$k]',k=key)
 assert len(node)==1 and node[0].text in (before,after),key
 if node[0].text==after:continue
 assert raw.count(before.encode())==1,key
 raw=raw.replace(before.encode(),after.encode(),1)
 changes.append(dict(key=key,source=source,before=before,after=after))
assert len(changes)==3
etree.fromstring(raw)
(p/'candidate.xml').write_bytes(raw)
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for c in changes:po.append(polib.POEntry(msgctxt=c['key'],msgid=c['source'],msgstr=c['after']))
po.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
print('Prepared',len(changes))
if '--submit' not in sys.argv:raise SystemExit
cool=p.parent/'peach-submission-staging-20261230/cooldown.json'
if cool.exists() and json.loads(cool.read_text())['until']>time.time():raise SystemExit('Cooldown active')
r=session.post(BASE+'/api/translations/f-droid/f-droid/sv/file/',data={'method':'translate','conflicts':'replace-translated'},files={'file':('sv.xml',raw,'application/xml')},timeout=120)
if r.status_code==429:
 cool.write_text(json.dumps({'until':time.time()+int(r.headers.get('Retry-After','3600'))})+'\n')
 raise SystemExit('Rate limited')
r.raise_for_status()
j=r.json() if r.content else {}
(p/'task.json').write_text(json.dumps(j,indent=2)+'\n')
if r.status_code==202:
 task=j['task_url'];assert task.startswith(BASE+'/api/tasks/')
 for _ in range(60):
  time.sleep(2);q=session.get(task,timeout=60);q.raise_for_status()
  if q.json().get('completed'):break
 else:raise SystemExit('Pending import')
time.sleep(2)
back=etree.fromstring(download('f-droid','f-droid'))
verified={c['key']:back.xpath('./string[@name=$k]',k=c['key'])[0].text==c['after'] for c in changes}
(p/'readback.json').write_text(json.dumps(verified,indent=2)+'\n')
assert all(verified.values())
print('Verified',len(verified))
