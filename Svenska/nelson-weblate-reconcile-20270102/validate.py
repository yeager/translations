from pathlib import Path
import collections,json,re,polib
p=Path(__file__).parent
src=json.loads((p.parent/'nelson-sv-web-20261231/source.json').read_text())
sv=json.loads((p/'sv-candidate.json').read_text())
assert src.keys()==sv.keys()
patterns={'printf':r'%(?:\d+\$)?[-+#0]*\d*(?:\.\d+)?(?:hh|ll|[hlLjzt])?[diouxXeEfFgGcrsa]', 'qt':r'%\d+\b','braces':r'\{[^{}]*\}','html':r'</?[A-Za-z][^<>]*?>'}
issues=[]
for k,v in sv.items():
 for name,fn in {
  'linebreaks':lambda s:s.count('\n'),
  'escaped-linebreaks':lambda s:s.count(r'\n'),
  'boundary-whitespace':lambda s:(s[:len(s)-len(s.lstrip())],s[len(s.rstrip()):]),
 }.items():
  if fn(k)!=fn(v):issues.append({'source':k,'target':v,'type':name})
 for name,pattern in patterns.items():
  a=collections.Counter(re.findall(pattern,k));b=collections.Counter(re.findall(pattern,v))
  if a!=b:issues.append({'source':k,'target':v,'type':name,'missing':list((a-b).elements()),'extra':list((b-a).elements())})
(p/'structure-check.json').write_text(json.dumps(issues,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for k,v in sv.items():po.append(polib.POEntry(msgid=k,msgstr=v))
po.save(str(p/'catalog.po'))
(p/'full-text.txt').write_text('\n'.join(sv.values())+'\n')
print(len(sv),'keys;',len(issues),'structure differences')
assert not issues
