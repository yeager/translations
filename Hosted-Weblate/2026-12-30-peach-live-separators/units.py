import sys,json,time
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'local-l10n-review-20261228'))
from weblate_api import request
rows=json.loads((root/'delta.json').read_text());report=[]
for d in rows:
 r=request('GET','/api/translations/peach/dev/sv/units/',params={'q':'key:'+d['key'],'page_size':5}).json()
 matches=[u for u in r['results'] if u['context']==d['key']]
 if len(matches)!=1:report.append({'key':d['key'],'result':'not-unique'});continue
 u=matches[0];path='/api/units/'+str(u['id'])+'/'
 if u['target']!=[d['before']] or u['source']!=[d['source']] or u['state']!=20:
  report.append({'key':d['key'],'result':'changed'});continue
 request('PATCH',path,json={'target':[d['after']],'state':20})
 v=request('GET',path).json()
 report.append({'key':d['key'],'id':u['id'],'target':v['target'],'verified':v['target']==[d['after']]})
 time.sleep(1)
(root/'unit-readback.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(report)
