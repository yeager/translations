import sys,json,time,polib,re,collections
from pathlib import Path
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
pattern=re.compile(r'%\([A-Za-z_][\w.]*\)[sdif]|(?<!%)%(?:\d+|[nLsdi])\b|(?<!\{)\{[A-Za-z_][\w.]*\}(?!\})')
def tokens(s):return collections.Counter(pattern.findall(s.replace('%%','')))
out=[]
for project,component in [('hypha','hypha-core'),('easyeffects','main'),('pypa','warehouse'),('noark','noark5'),('po4a','po4a'),('po4a','po4a-doc'),('peach','navigation'),('peach','catalog'),('peach','cleanup'),('peach','follow')]:
 r=session.get(f'{BASE}/api/translations/{project}/{component}/sv/file/',params={'format':'po'},timeout=90);r.raise_for_status()
 po=polib.pofile(r.text)
 for e in po:
  if e.obsolete:continue
  targets=list(e.msgstr_plural.items()) if e.msgid_plural else [(0,e.msgstr)]
  for i,t in targets:
   if not t:continue
   src=e.msgid if i==0 else e.msgid_plural
   a,b=tokens(src),tokens(t)
   if a!=b:out.append({'project':project,'component':component,'source':src[:400],'target':t[:400],'missing':dict(a-b),'extra':dict(b-a)})
 time.sleep(.35)
(p/'placeholder-findings.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('Findings',len(out))
