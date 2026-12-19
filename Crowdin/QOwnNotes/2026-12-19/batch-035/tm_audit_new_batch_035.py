import json,xml.etree.ElementTree as ET,html,re
from pathlib import Path
D=Path(__file__).parent
catalog=json.loads((D/'catalog.json').read_text());decisions=json.loads((D/'preflight-source-new-batch-035.json').read_text())
by_id={str(e['stringId']):e for e in catalog['entries']}; unique={}
for d in decisions:
 e=by_id[str(d['stringId'])]; s=e['source']; vals=list(s.values()) if isinstance(s,dict) else [s]
 for value in vals:unique[value]=value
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
     if en in unique:hits.append({'source':en,'target':sv})
    el.clear()
 res.append({'file':path.name,'translationUnits':n,'hits':hits})
agg={}
for comp in res:
 for row in comp['hits']:agg.setdefault(row['source'],{'source':row['source'],'variants':[],'compendia':[]});agg[row['source']]['variants'].append(row['target']);agg[row['source']]['compendia'].append(comp['file'])
for r in agg.values():r['variants']=sorted(set(r['variants']));r['compendia']=sorted(set(r['compendia']))
out={'compendia':[{'file':c['file'],'translationUnits':c['translationUnits'],'hits':len(c['hits'])} for c in res],'candidateCount':len(unique),'sourcesWithMatches':len(agg),'candidates':sorted(agg.values(),key=lambda z:z['source'].casefold()),'automaticAcceptance':False}
(D/'tm-audit-new-batch-035.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(json.dumps(out,ensure_ascii=False))
