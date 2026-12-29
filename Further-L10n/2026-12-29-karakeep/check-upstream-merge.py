from pathlib import Path
from urllib.request import urlopen
import json
p=Path(__file__).resolve().parent
old_sha='72f526571c2600be977d24b9a06fb4d465b0851a'
def flat(d,k=()):
 for n,v in d.items():
  if isinstance(v,dict):yield from flat(v,k+(n,))
  else:yield k+(n,),v
report={}
for area,rel in [('web','apps/web/lib/i18n/locales/sv/translation.json'),('mobile','apps/mobile/lib/i18n/locales/sv.json')]:
 with urlopen(f'https://raw.githubusercontent.com/karakeep-app/karakeep/{old_sha}/'+rel,timeout=30) as r:old=dict(flat(json.load(r)))
 cur=dict(flat(json.loads((p/'upstream'/rel).read_text())))
 prop=dict(flat(json.loads((p/'proposed'/rel).read_text())))
 changed=[k for k in old.keys()&cur.keys() if old[k]!=cur[k]]
 conflicts=[list(k) for k in changed if prop.get(k)!=cur[k] and prop.get(k)!=old[k]]
 report[area]={'upstream_changed_existing':len(changed),'conflicts':conflicts,'new_upstream_keys':len(cur.keys()-old.keys())}
(p/'qa/upstream-merge.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report))
