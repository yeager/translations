import json
from pathlib import Path
root=Path('original/batches/discourse-latest-current-20261130'); out=Path('reviews/discourse-latest/2026-11-30');out.mkdir(parents=True,exist_ok=True)
src=json.load(open(root/'source-strings.json')); trs=json.load(open(root/'branch-translations.json')); t={x['stringId']:x for x in trs}
visible=[s for s in src if not s.get('isHidden') and not s.get('isDuplicate')]
missing=[s for s in visible if s['id'] not in t]
# exclude IDs already present in release, reusing stable identifier and exact source text means no duplicate editing
R=json.load(open('original/discourse-tm-raw/project-4-branch-244-strings.json'))['strings']; by={s.get('identifier'):s for s in R}
shared=[];work=[];changed=[]
for s in missing:
 r=by.get(s.get('identifier'))
 if r and r.get('text')==s.get('text'):shared.append(s)
 else:
  if r: changed.append({'latest':s,'release':r})
  work.append(s)
report={'latestVisibleTotal':len(visible),'visibleWithTranslation':len(visible)-len(missing),'missingVisibleTotal':len(missing),'missingAlreadySameInRelease':len(shared),'latestMissingForReview':len(work),'sharedMissingExamples':[{'id':s['id'],'identifier':s['identifier']} for s in shared[:20]],'changedSourceWithReleaseIdentifier':len(changed)}
(out/'overlap-and-workplan.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
# current source snapshot of only latest-specific work; do not use any release copy to avoid duplicate submissions
(out/'latest-remaining-source.json').write_text(json.dumps(work,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False))
