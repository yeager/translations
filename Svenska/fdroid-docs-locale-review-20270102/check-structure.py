from pathlib import Path
import polib,re,collections,json
p=Path(__file__).parent
files={s:p.parent/'fdroid-weblate-po-upload-20270101'/(s+'.sv.po') for s in ['website-docs','website-pages','website-posts']}
patterns={
 'liquid':r'\{%.*?%\}|\{\{.*?\}\}',
 'html_attributes':r'\b(?:href|src)="[^"]+"',
 'markdown_destinations':r'\]\([^\n)]*\)',
 'inline_code':r'\x60([^\x60\n]+)\x60'
}
out={}
for name,path in files.items():
 po=polib.pofile(str(path));issues=[]
 for e in po:
  if e.obsolete:continue
  for rule,pat in patterns.items():
   f=lambda s:collections.Counter(re.findall(pat,s))
   missing=f(e.msgid)-f(e.msgstr)
   if missing:issues.append(dict(rule=rule,source=e.msgid,missing=list(missing.elements())))
 out[name]=dict(entries=len(po),issues=issues)
(p/'structure-check.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
for name,v in out.items():print(name,v['entries'],len(v['issues']))
