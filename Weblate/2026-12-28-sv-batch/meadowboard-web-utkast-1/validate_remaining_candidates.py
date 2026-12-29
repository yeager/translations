import collections, json, pathlib, re, sys, polib
D=pathlib.Path(__file__).parent
name=sys.argv[1]
src={'meadow':'blocked-draft-input/meadowboard/web/source.po','openhangar':'blocked-draft-input/openhangar/openhangar/source.po','rotorflight':'blocked-draft-input/rotorflight/rotorflight-configurator/source.po'}[name]
po=polib.pofile(str(D/src))
vals={}
if name=='meadow':
 for line in (D/'meadow-manual.tsv').read_text().splitlines():
  k,v=line.split('|',1);vals[int(k)]=v.replace('\\n','\n')
f=D/(name+'-model-candidates.jsonl')
if f.exists():
 for line in f.read_text().splitlines():
  row=json.loads(line);vals[row['i']]=row['text']
if name=='meadow' and (D/'meadow-overrides.tsv').exists():
 for line in (D/'meadow-overrides.tsv').read_text().splitlines():
  k,v=line.split('|',1);vals[int(k)]=v.replace('\\n','\n')
from icu_structure import structure
def sig(s):
 patterns=[
  r'\{\{\s*[\w.]+(?:[^{}]*?)\}\}',
  r'(?<!\{)\{\s*[A-Za-z_][\w.]*\s*(?=[,}])',
  r'(?<!\w)(?:zero|one|two|few|many|other|=\d+)\s*(?=\{)',
  r'%(?:\([\w.]+\))?[-+#0 ]*\d*(?:\.\d+)?[diouxXeEfFgGcrsa%]',
  r'</?[A-Za-z][^<>]*?>',
  r'\$\{[\w.]+\}',
 ]
 return [collections.Counter(re.sub(r'\s+','',x) for x in re.findall(p,s)) for p in patterns]+[s.count('#')]
bad=[];out=polib.POFile();out.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for i,e in enumerate(po):
 v=vals.get(i)
 if e.msgid_plural:
  if not isinstance(v,dict) or not all(isinstance(v.get(k),str) and v[k] for k in ('singular','plural')):
   bad.append({'i':i,'reason':'missing plural'});continue
  targets=[v['singular'],v['plural']];sources=[e.msgid,e.msgid_plural]
 else:
  if not isinstance(v,str) or not v:
   bad.append({'i':i,'reason':'missing'});continue
  targets=[v];sources=[e.msgid]
 def matches(s,t):
  try:
   if name=='meadow':return structure(s)==structure(t)
   return sig(s)==sig(t)
  except ValueError:return False
 issues=[j for j,(s,t) in enumerate(zip(sources,targets)) if not matches(s,t)]
 if issues:
  bad.append({'i':i,'reason':'format mismatch','forms':issues,'source':e.msgid,'target':v});continue
 n=polib.POEntry(msgid=e.msgid,msgid_plural=e.msgid_plural,msgctxt=e.msgctxt,flags=['fuzzy'])
 if e.msgid_plural:n.msgstr_plural={j:t for j,t in enumerate(targets)}
 else:n.msgstr=targets[0]
 out.append(n)
out.save(str(D/(name+'-format-checked-fuzzy.po')))
(D/(name+'-format-check.json')).write_text(json.dumps({'total':len(po),'format_pass':len(out),'excluded':bad},ensure_ascii=False,indent=2))
print('total',len(po),'format pass',len(out),'excluded',len(bad))
