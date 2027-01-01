from pathlib import Path
from collections import Counter
import json,re,polib
root=Path(__file__).resolve().parent
patterns={
 'markdown_destinations':r'\]\(([^)\s]+)\)',
 'liquid':r'{{.*?}}|{%.*?%}',
 'printf':r'%(?:\d+\$)?[sdif]',
 'inline_code':r'`([^`\n]+)`',
}
report={}
for p in sorted(root.glob('website-*.sv.po')):
 entries=polib.pofile(str(p)); result={'entries':len(entries)}
 for kind,pattern in patterns.items():
  differences=[]
  for e in entries:
   source=Counter(re.findall(pattern,e.msgid,re.S))
   target=Counter(re.findall(pattern,e.msgstr,re.S))
   if source-target:
    differences.append({'source':e.msgid[:160],'missing':dict(source-target),'added':dict(target-source)})
  result[kind]=differences
 report[p.name]=result
(root/'markup-audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
for name,r in report.items():
 print(name,r['entries'],{k:len(v) for k,v in r.items() if isinstance(v,list)})
