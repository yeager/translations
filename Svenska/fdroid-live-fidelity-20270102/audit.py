from pathlib import Path
import collections,json,re,xml.etree.ElementTree as ET,polib
p=Path(__file__).parent
def xml(f):
 r=ET.parse(f).getroot()
 return {(e.tag,e.get('name'),q.get('quantity') if q is not e else ''):''.join(q.itertext()) for e in r for q in (list(e) if e.tag=='plurals' else [e])}
def flatten(o,p=''):
 out={}
 if isinstance(o,dict):
  for k,v in o.items():out.update(flatten(v,p+'.'+k))
 elif isinstance(o,str):out[p]=o
 return out
patterns={'printf':r'%(?:\d+\$|\([^)]+\))?[-+#0]*\d*(?:\.\d+)?[sdifgxX]',
          'template':r'\{\{[^{}]+\}\}'}
reports={}
for c,ext,fn in [('f-droid','xml',xml),('website','json',lambda f:flatten(json.loads(f.read_text()))),('website-tutorials','json',lambda f:flatten(json.loads(f.read_text())))]:
 a=fn(p/f'{c}-en.{ext}');b=fn(p/f'{c}-sv.{ext}')
 issues=[]
 for k,v in a.items():
  if k not in b:continue
  for name,pat in patterns.items():
   x=collections.Counter(re.findall(pat,v));y=collections.Counter(re.findall(pat,b[k]))
   if x!=y:issues.append({'key':str(k),'type':name,'source':v,'target':b[k]})
 reports[c]={'source_entries':len(a),'target_entries':len(b),'missing':[str(k) for k in a if k not in b],'token_issues':issues}
a=polib.pofile(str(p/'fdroidserver-en.po'));b=polib.pofile(str(p/'fdroidserver-sv.po'))
reports['fdroidserver']={'source_entries':len(a),'target_entries':len(b),'untranslated':len(b.untranslated_entries()),'fuzzy':len(b.fuzzy_entries())}
(p/'report.json').write_text(json.dumps(reports,ensure_ascii=False,indent=2)+'\n')
for k,v in reports.items():print(k,{n:len(x) if isinstance(x,list) else x for n,x in v.items()})
