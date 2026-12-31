import json,pathlib,polib,re,collections
p=pathlib.Path(__file__).parent
def flat(o,prefix=''):
 if isinstance(o,dict):
  for k,v in o.items():yield from flat(v,prefix+'.'+k if prefix else k)
 else:yield prefix,o
pat=re.compile(r'\{\{[^{}]+\}\}|%(?:\([^)]+\))?[sdif]')
def tokens(s):return collections.Counter(pat.findall(s))
report={};risk=[]
for f in sorted((p/'inputs').glob('*.po')):
 c=f.stem
 en=dict(flat(json.loads((p/'inputs'/(c+'-en.json')).read_text())))
 src=polib.pofile(str(f));out=polib.POFile();out.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
 counts=collections.Counter()
 for e in src:
  if not e.msgctxt or e.obsolete:continue
  k=e.msgctxt;target=e.msgstr
  eng=en.get(k,en.get(k+'_other',en.get(k+'_one')))
  counts['units']+=1
  if not isinstance(eng,str):
   counts['missing_english']+=1;eng=e.msgid
  if not target:counts['empty']+=1
  if e.fuzzy:counts['fuzzy']+=1
  if tokens(e.msgid)!=tokens(target):
   counts['source_placeholder_mismatch']+=1
   risk.append(dict(component=c,key=k,reason='source_placeholder_mismatch',source=eng,swedish=target))
  if eng.strip()==target.strip() and len(eng)>12 and re.search(r'[a-zA-Z]{4}',eng):
   counts['identical_english_long']+=1
   risk.append(dict(component=c,key=k,reason='identical_english',source=eng,swedish=target))
  out.append(polib.POEntry(msgctxt=c+'.'+k,msgid=eng,msgstr=target))
 out.save(str(p/'qa'/(c+'.po')))
 (p/'qa'/(c+'.txt')).write_text('\n'.join(e.msgstr for e in out))
 report[c]=dict(counts)
(p/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
(p/'risk.json').write_text(json.dumps(risk,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False))
