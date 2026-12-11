import json,xml.etree.ElementTree as ET
from pathlib import Path
D=Path('/tmp/wireshark-tx-20261211');reuse=json.loads((D/'qt-50-reuse-108.json').read_text());new=json.loads((D/'batch-001-reviewed.json').read_text())+json.loads((D/'batch-002-reviewed.json').read_text())+json.loads((D/'batch-003-reviewed.json').read_text())+json.loads((D/'batch-004-reviewed.json').read_text())+json.loads((D/'batch-005-reviewed.json').read_text())+json.loads((D/'batch-006-reviewed.json').read_text())+json.loads((D/'batch-007-reviewed.json').read_text())+json.loads((D/'batch-008-reviewed.json').read_text());expected=[]
for x in reuse+new:
 if x.get('pluralized'):
  f=next(y['source_forms'] for y in json.loads((D/'plural-audit.json').read_text()) if y['id']==x['id']);key=x['key'];expected.append((x['context'],key,[x['target_one'],x['target']]))
 else:expected.append((x['context'],x['source'],[x['target']]))
root=ET.parse(D/'qt-50.sv.ts').getroot();messages=[]
for c in root.findall('context'):
 ctx=c.findtext('name') or ''
 for m in c.findall('message'):
  source=m.findtext('source') or '';tr=m.find('translation');vals=[n.text or '' for n in tr.findall('numerusform')] if tr is not None and tr.findall('numerusform') else [tr.text or ''] if tr is not None else [''];messages.append((ctx,source,vals))
missing=[]
for ctx,src,vals in expected:
 found=[x for x in messages if x[0]==ctx and x[1]==src and x[2]==vals]
 if not found:missing.append((ctx,src,vals))
print('downloaded full Qt TS messages',len(messages),'manual/reused rows',len(expected),'full-export exact matches',len(expected)-len(missing))
if missing:
 print('missing',missing[:10]);raise SystemExit(1)
print('every changed/reused row is present with exact target forms in fresh full export')
