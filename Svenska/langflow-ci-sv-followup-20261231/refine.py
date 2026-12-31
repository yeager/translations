#!/usr/bin/env python3
"""Apply reviewed terminology to the machine-assisted Langflow draft."""
import json,re
from pathlib import Path
r=Path(__file__).resolve().parent
ledger=json.loads((r/'ledger.json').read_text())
terms=dict(line.split('|',1) for line in (r/'terminology.tsv').read_text().splitlines() if line)
draft=json.loads((r/'sv-review.json').read_text())
for item in ledger:
    src=item['source']
    target=terms.get(src,item['target'])
    if sorted(re.findall(r'{{.*?}}',src))!=sorted(re.findall(r'{{.*?}}',target)):
        raise ValueError(item['key'])
    item['target']=target
    item['method']='terminology' if src in terms else item['method']
    draft[item['key']]=target
draft.update(json.loads((r/'existing-fixes.json').read_text()))
(r/'sv-refined.json').write_text(json.dumps(draft,ensure_ascii=False,indent=2)+'\n')
(r/'review-ledger.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
print(sum(x['method']=='terminology' for x in ledger),'terminology entries')
