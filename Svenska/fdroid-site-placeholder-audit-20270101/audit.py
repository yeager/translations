import re,polib,json,collections
from pathlib import Path
p=Path(__file__).parent
files={'docs':p.parent/'fdroid-site-current-source-20270101/website-docs.sv.po',**{n:p.parent/f'fdroid-website-readiness-20261231/website-{n}.sv.po' for n in ('pages','posts')}}
patterns={'liquid':r'{{.*?}}|{%.*?%}', 'url':r'https?://[^\s<>"\)\]]+', 'code':r'`[^`\n]+`', 'format':r'%(?:\d+\$)?[sdif]'}
issues=[];counts={}
for name,f in files.items():
 po=polib.pofile(str(f));counts[name]={'entries':len(po)}
 for i,e in enumerate(po):
  for typ,pattern in patterns.items():
   extract=lambda text: [v.rstrip(chr(96)+ '.,;:”’') if typ=='url' else v for v in re.findall(pattern,text)]
   a=collections.Counter(extract(e.msgid));b=collections.Counter(extract(e.msgstr))
   if a!=b:issues.append({'catalog':name,'index':i,'type':typ,'missing':list((a-b).elements()),'added':list((b-a).elements()),'source':e.msgid,'target':e.msgstr})
(p/'issues.json').write_text(json.dumps(issues,ensure_ascii=False,indent=2)+'\n')
print(counts,collections.Counter((x['catalog'],x['type']) for x in issues))
