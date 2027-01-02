from pathlib import Path
import polib,re,json,collections
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
patterns={
 'urls':r'https?://[^\s<>"\)]+',
 'templates':r'\{\{.*?\}\}|\{%.*?%\}',
 'inline_code':r'`[^`\n]+`',
}
results=[]
for e in po:
 if e.obsolete or not e.msgid:continue
 if e.msgid_plural:continue
 if not e.msgstr:
  results.append({'source':e.msgid,'target':'','kind':'empty'});continue
 for kind,pattern in patterns.items():
  a=collections.Counter(re.findall(pattern,e.msgid));b=collections.Counter(re.findall(pattern,e.msgstr))
  if a-b:
   results.append({'source':e.msgid,'target':e.msgstr,'kind':kind,'missing':list((a-b).elements())})
(p/'findings.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
print('Entries',len(po),'findings',len(results),dict(collections.Counter(r['kind'] for r in results)))
