import json,re,collections
from pathlib import Path
base=Path(__file__).parent
out=base/'rotorflight-adjustments-review-20261229';out.mkdir(exist_ok=True)
q={r['key']:r for r in json.loads((base/'rotorflight-current-alignment/current-review-queue.json').read_text())}
draft=json.loads((base/'rotorflight-receiver-review-20261229/sv-draft.json').read_text())
rx=re.compile(r'\$t\([^)]+\)|{{[^{}]+}}|\$\d+|</?\w+\b[^>]*>')
changes=[];seen=set()
for line in (base/'rotorflight-adjustments-sv.tsv').read_text().splitlines():
 k,sv=line.split('\t',1)
 sv=sv.replace('\\n','\n')
 assert k not in seen,k
 seen.add(k);r=q[k]
 assert collections.Counter(rx.findall(r['english']))==collections.Counter(rx.findall(sv)),k
 changes.append(dict(key=k,source=r['english'],before=r['proposal'],after=sv))
 draft[k]['message']=sv
(out/'reviewed.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(out/'sv-draft.json').write_text(json.dumps(draft,ensure_ascii=False,indent=2)+'\n')
print(len(changes))
