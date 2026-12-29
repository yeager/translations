import json
from pathlib import Path
src=json.load(open('full-tm-398-candidates.json'))
fix={
 ('nextcloud-budget--budget','Failed to save contact'):'Det gick inte att spara kontakten',
 ('nextcloud-budget--budget','Failed to delete contact'):'Det gick inte att ta bort kontakten',
 ('ferret--app','Forgot your password?'):'Har du glömt lösenordet?',
 ('scanopy--scanopy','Forgot your password?'):'Har du glömt lösenordet?',
 ('neodb--neodb','Request timeout (seconds)'):'Tidsgräns för begäran (sekunder)',
}
out=[]
for x in src:
 k=(x['project'],x['source'])
 if k in fix:
  out.append({**x,'after':fix.pop(k)})
assert not fix
Path('tm-context-398-plan.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
print(len(out))
