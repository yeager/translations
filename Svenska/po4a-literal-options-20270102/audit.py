from pathlib import Path
import sys,polib,re,collections,json,time
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
patterns={
 'long_flags':r'(?<![\w-])--[A-Za-z][\w-]*',
 'quoted_option':r"(?:option|parameter) '([^']+)'",
}

hits=[]
for component in ['po4a','po4a-doc','po4a-website']:
 r=session.get(f'{BASE}/api/translations/po4a/{component}/sv/file/',params={'format':'po'},timeout=90);r.raise_for_status()
 po=polib.pofile(r.text)
 for e in po:
  t=e.msgstr or ' '.join(e.msgstr_plural.values())
  if not t or e.obsolete:continue
  for kind,pat in patterns.items():
   source=[x for x in re.findall(pat,e.msgid) if not x.startswith('%')]
   missing=[x for x in source if x not in t]
   if missing:hits.append({'component':component,'kind':kind,'source':e.msgid,'target':t,'missing':missing})
 time.sleep(.4)
(p/'findings.json').write_text(json.dumps(hits,ensure_ascii=False,indent=2)+'\n')
print('Findings',len(hits))
for h in hits[:18]:print(h['component'],h['kind'],h['missing'][:4],h['source'][:80])
