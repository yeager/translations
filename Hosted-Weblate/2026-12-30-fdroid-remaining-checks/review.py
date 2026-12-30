from pathlib import Path
import sys,json,requests
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'weblate-sv-batch-20261228'))
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
fix={94540970:("kan inte öppna URL utan HTTPS: '{};","kan inte öppna en URL utan HTTPS: '{}';"),
15192924:('Styrgränssnitt för MythTV','Gränssnitt för att styra MythTV-klienten'),
15193373:('Casualspel utvecklat med libGDX','Lättsamt spel utvecklat med libGDX')}
records=[]
for i,(before,after) in fix.items():
 url=f'https://hosted.weblate.org/api/units/{i}/'
 r=s.get(url,timeout=60);r.raise_for_status();u=r.json()
 if u['target']!=[before]:
  records.append({'id':i,'skipped':'live changed'});continue
 record={'id':i,'source':u['source'][0],'before':before,'after':after,'flags':u['flags']}
 r=s.patch(url,json={'target':[after],'state':20},timeout=60)
 record['http']=r.status_code
 if r.ok:
  r=s.get(url,timeout=60);r.raise_for_status();v=r.json()
  record.update(verified=v['target']==[after],has_failing_check=v['has_failing_check'])
 records.append(record)
 print(record,flush=True)
(p/'results.json').write_text(json.dumps(records,ensure_ascii=False,indent=2))
