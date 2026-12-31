from pathlib import Path
from collections import Counter
import polib,re,json
r=Path(__file__).parent
p=polib.pofile('fdroid-posts-negation-followup-20261231/website-posts.sv.po')
patterns={'urls':r'https?://[^\s<>"\]\)]+','inline_code':r'`([^`\n]+)`'}
issues=[]
for e in p:
 if e.obsolete:continue
 for name,pat in patterns.items():
  a=Counter(re.findall(pat,e.msgid));b=Counter(re.findall(pat,e.msgstr))
  if a!=b:issues.append({'context':e.msgctxt,'source':e.msgid[:100],'kind':name,'missing':list((a-b).elements()),'extra':list((b-a).elements())})
report={'entries':sum(not e.obsolete for e in p),'checks':list(patterns),'issues':issues}
(r/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(report['entries'],'entries',len(issues),'differences')
raise SystemExit(bool(issues))
