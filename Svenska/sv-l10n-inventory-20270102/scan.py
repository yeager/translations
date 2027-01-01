import sys,json,time,polib
from pathlib import Path
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
projects=['noark','hypha','po4a','easyeffects','pypa','peach','f-droid']
results=[]
for project in projects:
 r=session.get(f'{BASE}/api/projects/{project}/components/',timeout=60);r.raise_for_status()
 j=r.json();cs=j if isinstance(j,list) else j['results']
 for c in cs:
  slug=c['slug']
  if slug=='glossary':continue
  r=session.get(f'{BASE}/api/translations/{project}/{slug}/sv/file/',params={'format':'po'},timeout=90)
  if r.status_code!=200:
   results.append({'project':project,'component':slug,'status':r.status_code});continue
  try:po=polib.pofile(r.text)
  except Exception as e:
   results.append({'project':project,'component':slug,'parse_error':type(e).__name__});continue
  missing=[]
  for e in po:
   if e.obsolete:continue
   forms=list(e.msgstr_plural.values()) if e.msgid_plural else [e.msgstr]
   if not forms or not all(forms):missing.append({'source':e.msgid[:300],'plural':bool(e.msgid_plural),'context':e.msgctxt})
  results.append({'project':project,'component':slug,'total':len(po),'missing':missing,'fuzzy':len(po.fuzzy_entries())})
  time.sleep(.35)
(p/'inventory.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
for x in results:
 if x.get('missing'):print(x['project'],x['component'],len(x['missing']),[m['source'][:75] for m in x['missing'][:2]])
