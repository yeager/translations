import sys,json,time,email.utils
from pathlib import Path
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
cool=p.parent/'peach-submission-staging-20261230/cooldown.json'
for c in ['navigation','catalog','cleanup','follow','manage','onboarding','server','settings','shell','cli','dev']:
 for lang in ['en','sv']:
  if cool.exists() and json.loads(cool.read_text())['until']>time.time():raise SystemExit('Cooldown active')
  r=session.get(BASE+f'/api/translations/peach/{c}/{lang}/file/',timeout=120)
  if r.status_code==429:
   try:until=time.time()+int(r.headers.get('Retry-After','3600'))
   except ValueError:until=time.time()+3600
   cool.write_text(json.dumps({'until':until})+'\n');raise SystemExit('Rate limited')
  r.raise_for_status()
  (p/f'{c}.{lang}.json').write_bytes(r.content)
  time.sleep(2)
print('Downloaded 11 bilingual catalogs')
