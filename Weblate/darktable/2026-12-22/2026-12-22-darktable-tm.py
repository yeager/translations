import json, polib, xml.etree.ElementTree as ET
from pathlib import Path
base=Path(__file__).parent
src=polib.pofile(str(base/'2026-12-22-darktable-ui-en.po'))
sv=polib.pofile(str(base/'2026-12-22-darktable-upstream-sv-5.8.0.po'))
def key(e): return (e.msgctxt,e.msgid,e.msgid_plural)
sm={key(e):e for e in src if not e.obsolete}; tm={key(e) for e in sv if not e.obsolete}
missing=[e.msgid for k,e in sm.items() if k not in tm]
files=[Path('tools/swedish-tm/sv-weblate.tmx'),Path('tools/swedish-tm/sv-gnome.tmx'),Path('tools/swedish-tm/sv-crowdin.tmx')]
found={s:[] for s in missing}
for f in files:
 if not f.exists(): continue
 for _,el in ET.iterparse(f,events=('end',)):
  if el.tag.rsplit('}',1)[-1]!='tu': continue
  en=svt=None
  for tuv in el:
   lang=tuv.attrib.get('{http://www.w3.org/XML/1998/namespace}lang','').lower()
   seg=next((x for x in tuv if x.tag.rsplit('}',1)[-1]=='seg'),None)
   if seg is not None:
    val=''.join(seg.itertext())
    if lang.startswith('en'): en=val
    if lang.startswith('sv'): svt=val
  if en in found and svt: found[en].append({'tm':str(f),'sv':svt})
  el.clear()
out={'source_count':len(sm),'upstream_sv_count':len(tm),'missing_source_strings':missing,'exact_tm_candidates':{s:v for s,v in found.items() if v}}
(base/'2026-12-22-darktable-tm-candidates.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('missing',len(missing),'with TM',len(out['exact_tm_candidates']),'candidates',sum(map(len,out['exact_tm_candidates'].values())))
