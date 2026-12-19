import json,re,yaml
from pathlib import Path
D=Path(__file__).parent
cor=json.loads((D/'corrected-existing.json').read_text()); proofs=json.loads((D/'correction-candidate-verification.json').read_text());before=json.loads((D/'target-rows-before.json').read_text());sources=json.loads((D/'source-rows.json').read_text());projection=json.loads((D/'active-api-projection-after.json').read_text())
pend={int(x['stringId']) for x in proofs if x['oldTranslationApprovalRecords']};tby={int(x['stringId']):x for x in before};sby={int(x['id']):x for x in sources}
raw=(D/'reviewed-full-sv.yml').read_text();root=yaml.compose(raw)
def get(node,parts):
 for part in parts:
  assert isinstance(node,yaml.MappingNode)
  node=next(v for k,v in node.value if k.value==part)
 return node
def patch(n,value):
 rendered=json.dumps(value,ensure_ascii=False,separators=(',',':'))
 if isinstance(n,yaml.MappingNode):return n.start_mark.index,n.value[-1][1].end_mark.index,rendered
 if n.style in ('|','>'):
  line=raw.rfind('\n',0,n.end_mark.index)+1;indent=raw[line:n.end_mark.index]
  return n.start_mark.index,n.end_mark.index,rendered+'\n'+indent
 return n.start_mark.index,n.end_mark.index,rendered
edits=[]
for sid in sorted(pend):
 old=tby[sid]
 value={x['pluralForm']:x['text'] for x in old.get('plurals',[])} if old.get('plurals') else old.get('text')
 key=sby[sid]['context'].replace('root -> ','').replace(' -> ','.').split('.')
 edits.append(patch(get(root,('sv',)+tuple(key)),value))
for a,b,v in sorted(edits,reverse=True):raw=raw[:a]+v+raw[b:]
(D/'server-effective-after.yml').write_text(raw)
loaded=yaml.safe_load(raw)['sv'];
def walk(obj,path=()):
 if isinstance(obj,dict):
  for k,v in obj.items():yield from walk(v,path+(str(k),))
 elif isinstance(obj,str):yield path,obj
flat={'.'.join(p):v for p,v in walk(loaded)}
def lookup(path):
 obj=loaded
 try:
  for part in path.split('.'):obj=obj[part]
  return obj
 except (KeyError,TypeError):return None
issues=[]
for s in sources:
 if s.get('isHidden') is not False:continue
 sid=int(s['id']);key=s['context'].replace('root -> ','').replace(' -> ','.');expected=projection[str(sid)]
 if key.endswith('.zero_0'):
  parent=lookup(key[:-len('.zero_0')]);actual=parent.get('zero') if isinstance(parent,dict) else None
 elif isinstance(expected,dict):
  actual=lookup(key)
  if isinstance(actual,dict):actual={k:v for k,v in actual.items() if k in expected}
  else:actual=None
 else:actual=lookup(key)
 if isinstance(actual,dict) and isinstance(expected,dict):actual={k:(v.rstrip('\n') if isinstance(v,str) else v) for k,v in actual.items()}
 elif isinstance(actual,str):actual=actual.rstrip('\n')
 if actual!=expected:issues.append({'stringId':sid,'identifier':s['identifier'],'yaml':actual,'api':expected})
assert not issues,issues[:20]
report={'activeStrings':sum(x.get('isHidden') is False for x in sources),'verifiedAgainstActiveApiProjection':True,'pendingPreviouslyApprovedCorrectionsRolledBackToActiveText':len(pend),'allVisibleValuesExact':True,'issues':issues}
(D/'server-effective-projection-check.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False,indent=2))
