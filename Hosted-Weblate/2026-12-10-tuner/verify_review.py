import json,urllib.request
from pathlib import Path
D=Path(__file__).parent
p=Path('/home/yeager/.config/l10n/hosted-weblate.env')
t=next(x.split('=',1)[1].strip().strip('"\'') for x in p.read_text().splitlines() if x.startswith('HOSTED_WEBLATE_TOKEN='))
h={'Authorization':'Token '+t,'Accept':'application/json'}
def get(url):
 with urllib.request.urlopen(urllib.request.Request(url,headers=h),timeout=60) as r:return json.load(r)
allchanges=json.loads((D/'catalog-review-proposals.json').read_text())+json.loads((D/'glossary-review.json').read_text())['rows']
changes={x['id']:x for x in allchanges if x['old_target']!=x['new_target']}
readbacks={}; summaries={}; blockers=[]; mismatches=[]
for slug in ['countries-languages','glossary']:
 url=f'https://hosted.weblate.org/api/translations/tuner/{slug}/sv/units/?page_size=100';rows=[]
 while url:
  page=get(url);rows.extend(page.get('results',[]));url=page.get('next')
 byid={u['id']:u for u in rows}
 for uid,x in changes.items():
  u=byid.get(uid)
  if not u:continue
  target=(u.get('target') or [''])[0]
  if target!=x['new_target']:
   if u.get('state')==100 and uid==221757003 and not target:
    blockers.append({'id':uid,'position':u['position'],'source':x['source'],'proposed_target':x['new_target'],'live_target':target,'reason':'Weblate marks unit read-only; PATCH returns permission_denied: The string is read-only.'})
   else:mismatches.append({'id':uid,'source':x['source'],'expected':x['new_target'],'actual':target,'state':u.get('state')})
 readbacks[slug]=rows
 (D/f'{slug}.readback.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 stats=get(f'https://hosted.weblate.org/api/translations/tuner/{slug}/sv/')
 summaries[slug]={'total':stats.get('total'),'translated':stats.get('translated'),'untranslated':stats.get('total',0)-stats.get('translated',0),'fuzzy':stats.get('fuzzy'),'failing_checks':stats.get('failing_checks'),'line_reviewed':len(rows)}
result={'components':summaries,'catalog_rows_reviewed':len(json.loads((D/'catalog-review-proposals.json').read_text())),'glossary_rows_reviewed':len(json.loads((D/'glossary-review.json').read_text())['rows']),'changed_strings':len(changes),'changes_readback_verified':len(changes)-len(blockers)-len(mismatches),'read_only_blockers':blockers,'other_mismatches':mismatches}
(D/'api-readback-summary.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result,ensure_ascii=False,indent=2))
if mismatches:raise SystemExit(2)
