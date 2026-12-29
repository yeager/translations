import json,glob,collections,pathlib,re,polib
from lxml import etree as E
P=pathlib.Path
base=P('../gonnect-sv-review/swedish-tm')
units={}
files_in=['helixscreen-current-proposals.po','darktable-context-396.po','abstract-results-complete-local.po','libreget-current-proposals.po','yumaplayer-reviewed.po','openhangar-upstream-current-draft.po','meadow-format-checked-fuzzy.po','rotorflight-context-395.po','pokemon-studio-reviewed.po']
for name in files_in:
 for e in polib.pofile(name):
  en=e.msgid
  if e.msgstr and not e.msgid_plural and 3<=len(en.split())<=20 and len(en)<300:
   units.setdefault(en,[]).append((name,e.msgstr,e.msgctxt or '',e.msgctxt or ''))
votes=collections.defaultdict(lambda:collections.defaultdict(set));errs=[];files=sorted(base.rglob('*.tmx'))
for f in files:
 try:
  for _,el in E.iterparse(str(f),events=('end',),tag='tu',huge_tree=True):
   seg={}
   for v in el.findall('tuv'):
    z=v.find('seg')
    if z is not None:seg[v.get('{http://www.w3.org/XML/1998/namespace}lang')]=''.join(z.itertext())
   a,b=seg.get('en'),seg.get('sv')
   if a in units and b:votes[a][b].add(str(f.relative_to(base)))
   el.clear()
   while el.getprevious() is not None:del el.getparent()[0]
 except E.XMLSyntaxError as exc:errs.append([str(f),str(exc)[:150]])
for f in sorted((base/'po').rglob('*.po')):
 for e in polib.pofile(str(f)):
  if e.msgid in units and e.msgstr and not e.fuzzy:votes[e.msgid][e.msgstr].add(str(f.relative_to(base)))
out=[]
for en,choices in votes.items():
 ranked=sorted(choices.items(),key=lambda x:len(x[1]),reverse=True)
 sv,src=ranked[0]
 if len(src)<2 or (len(ranked)>1 and len(src)<3*len(ranked[1][1])):continue
 for project,current,url,context in units[en]:
  if current.casefold()!=sv.casefold():
   out.append(dict(project=project,source=en,target=current,suggestion=sv,url=url,context=context,sources=sorted(src)))
P('blocked-tm-399-candidates.json').write_text(json.dumps(out,ensure_ascii=False))
P('blocked-tm-399-summary.json').write_text(json.dumps({'tmx_files':len(files),'parse_errors':errs,'unique_source_candidates':len(units),'matched_source_strings':len(votes),'suggestions':len(out),'warning':'Overlapping memories are not independent votes; suggestions require contextual review.'},ensure_ascii=False,indent=2))
print('TMX',len(files),'matched',len(votes),'suggestions',len(out),'parse errors',len(errs))
