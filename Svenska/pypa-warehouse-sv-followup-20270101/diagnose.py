import sys,json
from pathlib import Path
r=Path(__file__).resolve().parent
sys.path.insert(0,str(r.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
def get(path):
 if not path.startswith(BASE+'/api/'):raise ValueError('Unexpected URL')
 q=session.get(path,timeout=60)
 q.raise_for_status()
 return q.json()
task=get(json.loads((r/'task.json').read_text())['url'])
units=[]
for source in ['workflow.yml','Url']:
 q=session.get(BASE+'/api/translations/pypa/warehouse/sv/units/',params={'q':'source:='+source},timeout=60)
 q.raise_for_status()
 matches=[u for u in q.json()['results'] if u['source']==[source]]
 assert len(matches)==1
 units.append({k:matches[0].get(k) for k in ['id','source','target','state','translated','web_url']})
report={'task_completed':task.get('completed'),'import_result':{k:task.get('result',{}).get(k) for k in ['accepted','skipped','not_found','total']},'units':units}
(r/'diagnosis.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print([(u['source'][0],u['state']) for u in units])
