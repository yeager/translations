import json, xml.etree.ElementTree as ET
from pathlib import Path
P=Path(__file__).parent
src=json.load(open(P/'preupload-current-0026.json'))
keys={r['source'][0]:r['context'] for r in src}
files=[Path('tools/swedish-tm/sv-weblate.tmx'),Path('tools/swedish-tm/sv-gnome.tmx'),Path('tools/swedish-tm/sv-crowdin.tmx')]
found={s:[] for s in keys}
for f in files:
 if not f.exists(): continue
 for _,el in ET.iterparse(f,events=('end',)):
  if el.tag.rsplit('}',1)[-1]!='tu': continue
  en=sv=None
  for tuv in el:
   lang=tuv.attrib.get('{http://www.w3.org/XML/1998/namespace}lang','').lower()
   seg=next((x for x in tuv if x.tag.rsplit('}',1)[-1]=='seg'),None)
   if seg is not None:
    val=''.join(seg.itertext())
    if lang.startswith('en'): en=val
    if lang.startswith('sv'): sv=val
  if en in keys and sv:
   found[en].append({'tm':str(f),'sv':sv})
  el.clear()
out={keys[s]:matches for s,matches in found.items() if matches}
json.dump(out,open(P/'swedish-tm-exact-0026.json','w'),ensure_ascii=False,indent=2)
print(json.dumps({'tm_files_checked':[str(f) for f in files if f.exists()],'exact_sources_with_candidates':len(out),'candidate_count':sum(len(v) for v in out.values())},ensure_ascii=False))
