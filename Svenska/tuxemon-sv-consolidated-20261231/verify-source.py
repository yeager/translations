import collections,json,os,string
from pathlib import Path
import polib
source=polib.pofile(str(Path.home()/'.cache/tuxemon-runtime-sv-20261231/mods/tuxemon/l18n/en_US/LC_MESSAGES/base.po'))
target=polib.pofile('catalog.po')
src=collections.defaultdict(list)
for e in source: src[e.msgid].append(e.msgstr)
dst={e.msgid:e.msgstr for e in target}
def fields(s):
 return collections.Counter((field,conv or '',spec or '') for _,field,spec,conv in string.Formatter().parse(s) if field is not None)
conflicts={k:v for k,v in src.items() if len(set(v))>1}
assert set(src)==set(dst)
assert all(dst.values())
bad=[]
for k,vs in src.items():
 for v in set(vs):
  try:
   if fields(v)!=fields(dst[k]):bad.append({'key':k,'source':v,'target':dst[k]})
  except ValueError as ex:bad.append({'key':k,'error':str(ex)})
report={'source_entries':len(source),'unique_keys':len(src),'translated':len(dst),'conflicting_source_values':conflicts,'format_differences':bad}
Path('source-verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print('Source entries',len(source),'unique',len(src),'conflicts',len(conflicts),'format differences',len(bad))
