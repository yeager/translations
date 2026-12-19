import json,xml.etree.ElementTree as ET,html
from pathlib import Path
D=Path(__file__).parent
x=json.loads((D/'catalog.json').read_text());entries=x['entries']
unique={json.dumps(e['source'],ensure_ascii=False,sort_keys=True):e['source'] for e in entries}
files=[Path.home()/'.codex/worktrees/swedish-tm/sv-crowdin.tmx',Path.home()/'.codex/worktrees/swedish-tm/sv-weblate.tmx',Path.home()/'.codex/worktrees/swedish-tm/sv-gnome.tmx']
ns='{http://www.w3.org/XML/1998/namespace}lang';res=[]
for path in files:
 hits=[];n=0
 if path.exists():
  for _,el in ET.iterparse(path,events=('end',)):
   if el.tag.endswith('tu'):
    langs={}
    for tuv in el:
     if not tuv.tag.endswith('tuv'):continue
     lang=(tuv.attrib.get(ns) or tuv.attrib.get('lang') or '').lower();seg=next((z for z in tuv.iter() if z.tag.endswith('seg')),None)
     if seg is not None:langs[lang]=html.unescape(''.join(seg.itertext()))
    en=langs.get('en') or langs.get('en-us') or langs.get('en-gb');sv=langs.get('sv') or langs.get('sv-se')
    if en and sv:
     n+=1
     key=json.dumps(en,ensure_ascii=False,sort_keys=True)
     if key in unique:hits.append({'source':en,'target':sv})
    el.clear()
 res.append({'file':path.name,'translationUnits':n,'hits':hits})
aggregate={}
for comp in res:
 for row in comp['hits']:aggregate.setdefault(json.dumps(row['source'],ensure_ascii=False,sort_keys=True),{'source':row['source'],'variants':[],'compendia':[]});aggregate[json.dumps(row['source'],ensure_ascii=False,sort_keys=True)]['variants'].append(row['target']);aggregate[json.dumps(row['source'],ensure_ascii=False,sort_keys=True)]['compendia'].append(comp['file'])
for r in aggregate.values():r['variants']=sorted(set(r['variants']));r['compendia']=sorted(set(r['compendia']))
out={'checkedAt':__import__('time').strftime('%Y-%m-%dT%H:%M:%SZ',__import__('time').gmtime()),'compendia':[{k:v for k,v in c.items() if k!='hits'}|{'hits':len(c['hits'])} for c in res],'uniqueEnglishSources':len(unique),'sourcesWithMatches':len(aggregate),'sourcesWithMultipleVariants':sum(len(x['variants'])>1 for x in aggregate.values()),'candidates':sorted(aggregate.values(),key=lambda z:str(z['source']).casefold()),'automaticAcceptance':False}
(D/'tm-audit-new-batch-017.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('candidates',)},ensure_ascii=False))
