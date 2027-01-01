from pathlib import Path
import json,re,sys,polib
root=Path(__file__).resolve().parent
build=Path(sys.argv[1])
site=build/'site-output'
report={}
for name in ('docs','pages','posts'):
 p=polib.pofile(str(root/f'website-{name}.sv.po'))
 assert all(e.msgstr and 'fuzzy' not in e.flags for e in p)
 report[name]={'entries':len(p),'untranslated_or_fuzzy':0}
for name,needle in [
 ('sv/index.html','F-Droid'),
 ('sv/docs/Inclusion_Policy/index.html','Aktivt underhåll'),
 ('sv/tutorials/recieve-taler-donations/index.html','Ta emot Taler-donationer')]:
 html=(site/name).read_text()
 assert re.search(r'<html[^>]*lang="sv"',html) and needle in html,name
 report[name]={'lang':'sv','content_verified':True}
for name in ('strings','tutorials'):
 a=json.loads((build/f'site/_data/{name}.json').read_text())
 b=json.loads((root/f'{name}.sv.json').read_text())
 def check(a,b):
  if isinstance(a,dict):
   assert set(a)==set(b)
   for k in a:check(a[k],b[k])
  else:assert isinstance(b,str) and b
 check(a,b)
 report[name]={'keys_complete':True}
(root/'build-verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False))
