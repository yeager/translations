"""Audit printf argument types and positions in active saved Cacti translations."""
import collections,json,pathlib,re,polib
root=pathlib.Path(__file__).parent
catalogs=root.parent/'cacti-sv/remote-after'
# Do not interpret prose such as "80% of" as a format placeholder.
token=re.compile(r"%%|%(?:(\d+)\$)?(?:[-+0#]|'.)*\d*(?:\.\d+)?([bcdeEfFgGhHosuxX])")
def arguments(text):
 result=[];implicit=0
 for m in token.finditer(text):
  if m.group()=='%%':continue
  position=int(m[1]) if m[1] else None
  if position is None:
   implicit+=1;position=implicit
  result.append((position,m[2]))
 return sorted(result)
report={'scope':'Active non-fuzzy saved PO entries; printf position and conversion only',
        'components':{},'findings':[]}
for file in sorted(catalogs.glob('*.po')):
 count=formatted=plural=0
 for entry in polib.pofile(str(file)):
  if entry.obsolete or entry.fuzzy:continue
  count+=1
  if entry.msgid_plural:
   # Different languages can have different plural categories.
   source=arguments(entry.msgid)+arguments(entry.msgid_plural)
   targets=list(entry.msgstr_plural.values())
   plural+=len(targets)
   if source:formatted+=1
   for index,target in entry.msgstr_plural.items():
    expected=arguments(entry.msgid if int(index)==0 else entry.msgid_plural)
    actual=arguments(target)
    if expected!=actual:report['findings'].append({'component':file.stem,'source':entry.msgid,'plural_index':index,'expected':expected,'actual':actual})
  elif entry.msgstr:
   expected,actual=arguments(entry.msgid),arguments(entry.msgstr)
   if expected:formatted+=1
   if expected!=actual:report['findings'].append({'component':file.stem,'source':entry.msgid,'expected':expected,'actual':actual})
 report['components'][file.stem]={'active':count,'format_bearing':formatted,'plural_targets':plural}
(root/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print('Components',len(report['components']),'findings',len(report['findings']))
