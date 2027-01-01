from pathlib import Path
import sys,re,json,collections
import polib
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
r=session.get(BASE+'/api/translations/peach/dev/sv/file/',params={'format':'po'},timeout=120);r.raise_for_status()
po=polib.pofile(r.text)
patterns={
 'interpolation':r'\{\{[^{}]+\}\}',
 'cli_flags':r'(?<![\w-])--[A-Za-z][A-Za-z0-9-]*',
 'format':r'%(?:\d+\$)?[-+#0]*\d*(?:\.\d+)?[sdif]',
}
issues=[]
for e in po:
 if e.obsolete:continue
 for kind,pattern in patterns.items():
  a=collections.Counter(re.findall(pattern,e.msgid));b=collections.Counter(re.findall(pattern,e.msgstr))
  if a!=b:issues.append(dict(key=e.msgctxt,kind=kind,source=e.msgid,target=e.msgstr,missing=list((a-b).elements()),extra=list((b-a).elements())))
 if re.search(r'[\u4e00-\u9fff]',e.msgstr):
  issues.append(dict(key=e.msgctxt,kind='han_in_target',source=e.msgid,target=e.msgstr))
(p/'candidates.json').write_text(json.dumps(issues,ensure_ascii=False,indent=2)+'\n')
print('Entries',len(po),'candidates',collections.Counter(x['kind'] for x in issues))
for x in issues[:35]:print(x['key'],x['kind'],str(x.get('missing')),str(x.get('extra')),repr(x['target'])[:110])
