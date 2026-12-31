from pathlib import Path
import re,polib,json
root=Path(__file__).resolve().parent
tick=chr(96)
def versions(s):
 s=re.sub(tick*3+r'[\s\S]*?'+tick*3+'|'+tick+'[^'+tick+']*'+tick+r'|https?://[^\s)>]+|<[^>]+>',' ',s)
 return set(re.findall(r'(?<![\w.])\d+(?:\.\d+)+(?!\w)',s))
report=[]
for f in sorted(root.glob('website-*.po')):
 p=polib.pofile(str(f))
 for i,e in enumerate(p):
  for v in sorted(versions(e.msgid)):
   if v not in e.msgstr and v.replace('.',',') not in e.msgstr:
    report.append(dict(component=f.name,index=i,version=v,source=e.msgid,translation=e.msgstr))
(root/'version-audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print('Kandidater för manuell kontroll:',len(report))
