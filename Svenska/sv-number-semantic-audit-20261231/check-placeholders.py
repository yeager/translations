import pathlib,polib,re,json
r=pathlib.Path(__file__).parent
pat=re.compile(r'%\([^)]+\)[#0+ -]*\d*(?:\.\d+)?[a-zA-Z]|%(?:\d+\$)?[#0+ -]*\d*(?:\.\d+)?[diouxXeEfFgGcrsa%]|\{[a-zA-Z_][\w.]*\}|\{\d+\}')
from collections import Counter
out=[]
for f in r.glob('*.po'):
 if not f.read_bytes().lstrip().startswith((b'#',b'msgid',b'msgctxt')):continue
 for e in polib.pofile(str(f)):
  if e.obsolete or not e.msgid or not e.msgstr or e.msgid_plural:continue
  a,b=Counter(pat.findall(e.msgid)),Counter(pat.findall(e.msgstr))
  if a!=b:out.append({'file':f.name,'source':e.msgid,'target':e.msgstr,'missing':list((a-b).elements()),'extra':list((b-a).elements())})
(r/'placeholder-candidates.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('Kandidater',len(out))
