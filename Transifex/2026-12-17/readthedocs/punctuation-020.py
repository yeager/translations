import json,re
from pathlib import Path
q=json.loads(Path('review-batch-020.json').read_text()); issues=[]
def end(s):
 s=s.rstrip()
 # Ignore markup closing tags and quotes/brackets after punctuation
 s=re.sub(r'(?:</[^>]+>|[\"”’»›)\]}])+$','',s).rstrip()
 m=re.search(r'([.!?…:;])$',s)
 return m.group(1) if m else ''
for x in q:
 for k,src in x['source'].items():
  tgt=x['target'].get(k,'')
  a,b=end(src),end(tgt)
  if a!=b: issues.append({'row':x['row'],'source_end':a,'target_end':b,'source':src,'target':tgt})
Path('terminal-punctuation-020.json').write_text(json.dumps({'entries_checked':sum(len(x['source']) for x in q),'warnings':len(issues),'issues':issues},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'entries_checked':sum(len(x['source']) for x in q),'warnings':len(issues),'issues':issues},ensure_ascii=False))
