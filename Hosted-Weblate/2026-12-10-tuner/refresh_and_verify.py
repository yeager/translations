import json,time,urllib.request
from pathlib import Path
D=Path(__file__).parent
p=Path('/home/yeager/.config/l10n/hosted-weblate.env')
t=next(x.split('=',1)[1].strip().strip('"\'') for x in p.read_text().splitlines() if x.startswith('HOSTED_WEBLATE_TOKEN='))
h={'Authorization':'Token '+t,'Accept':'application/json'}
def get(url):
 for attempt in range(6):
  try:
   with urllib.request.urlopen(urllib.request.Request(url,headers=h),timeout=60) as r:return json.load(r)
  except Exception:
   if attempt==5:raise
   time.sleep(2**attempt)
expected={'tuner-ui':json.load(open(D/'tuner-ui.live.json')),'extra':json.load(open(D/'extra.live.json')),
 'countries-languages':json.load(open(D/'countries-languages.readback.json')),'glossary':json.load(open(D/'glossary.readback.json'))}
manual={x['id']:x['new_target'] for x in json.load(open(D/'glossary-review.json'))['rows']}
summary={};blockers=[];mismatches=[];allrows={}
for slug in expected:
 url=f'https://hosted.weblate.org/api/translations/tuner/{slug}/sv/units/?page_size=100';rows=[]
 while url:
  page=get(url);rows.extend(page.get('results',[]));url=page.get('next')
 actual={u['id']:u for u in rows};prior={u['id']:u for u in expected[slug]}
 if actual.keys()!=prior.keys():mismatches.append({'component':slug,'expected_ids':len(prior),'actual_ids':len(actual),'added':list(actual.keys()-prior.keys()),'removed':list(prior.keys()-actual.keys())})
 for uid,u in actual.items():
  old=prior.get(uid)
  if not old:continue
  if u.get('source')!=old.get('source'):mismatches.append({'component':slug,'id':uid,'reason':'source changed'})
  targ=(u.get('target') or [''])[0];expected_t=(old.get('target') or [''])[0]
  if uid in manual and not expected_t:expected_t=manual[uid]
  if targ!=expected_t:
   if uid==221757003 and not targ and u.get('state')==100:blockers.append({'component':slug,'id':uid,'source':u['source'][0],'proposed_target':manual[uid],'live_target':'','reason':'string is read-only; API refuses PATCH'})
   else:mismatches.append({'component':slug,'id':uid,'source':u['source'][0],'expected':expected_t,'actual':targ})
 allrows[slug]=rows
 (D/f'{slug}.readback.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 st=get(f'https://hosted.weblate.org/api/translations/tuner/{slug}/sv/')
 summary[slug]={'total':st.get('total'),'translated':st.get('translated'),'untranslated':st.get('total',0)-st.get('translated',0),'fuzzy':st.get('fuzzy'),'failing_checks':st.get('failing_checks'),'rows_read_back':len(rows)}
# Exact duplicate consistency across all components, with a local TM proposal for the read-only blank.
import collections
pairs=collections.defaultdict(set)
for comp,rows in allrows.items():
 for u in rows:
  src='\n'.join(u.get('source') or []);ctx=u.get('context') or '';target='\n'.join(u.get('target') or [])
  if u['id']==221757003 and not target:target=manual[u['id']]
  pairs[(src,ctx)].add(target)
conflicts=[{'source':k[0],'context':k[1],'targets':sorted(v)} for k,v in pairs.items() if len(v)>1]
result={'components':summary,'rows_read_back':sum(len(v) for v in allrows.values()),'unique_source_context_pairs':len(pairs),'duplicate_source_context_conflicts':conflicts,'read_only_blockers':blockers,'other_mismatches':mismatches}
(D/'api-readback-summary.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result,ensure_ascii=False,indent=2))
if mismatches or conflicts:raise SystemExit(2)
