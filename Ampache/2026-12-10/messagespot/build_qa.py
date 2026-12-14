import json,csv,subprocess
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'live.json').read_text()); byid={u['id']:u for u in rows}
review=[]
for f in sorted(D.glob('review-new-*.json')):
 if f.name=='review-new-000-027.json' or f.name=='review-new-028-044.json' or f.name=='review-new-045-062.json' or f.name=='review-new-063-074.json' or f.name=='review-new-075-103.json':
  review.extend(json.loads(f.read_text())['rows'])
# Keep only the 104 new strings (refinement records are superseded in their batch files).
review.sort(key=lambda x:x['new_index'])
by_index={x['new_index']:x for x in review}
if len(by_index)!=104:raise ValueError(f'expected 104 reviewed new rows; got {len(by_index)}')
review=[by_index[i] for i in range(104)]
# Also verify each saved target is still present in the API snapshot.
def q(s):return json.dumps(s,ensure_ascii=False)
out=['msgid ""','msgstr ""','"Language: sv_SE\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','']
targets=[]
for rec in review:
 u=byid[rec['id']]; src=u.get('source') or {};tr=u.get('translation') or {};order=u['appearance_order']
 if not tr:raise ValueError(f'empty translation at order {order}')
 if set(src)!=set(tr):raise ValueError(f'plural-form mismatch at {order}: {set(src)} {set(tr)}')
 if not rec.get('api_readback'):raise ValueError(f'missing API readback receipt at {order}')
 for form,value in tr.items():
  saved=rec['target_after'] if isinstance(rec['target_after'],dict) else {'other':rec['target_after']}
  if saved.get(form)!=value:raise ValueError(f'review/snapshot mismatch at {order}/{form}')
 targets.extend(tr.values())
 out += [f'#: {rec["id"]}']
 if 'one' in src and 'other' in src:
  out += [f'msgid {q(src["one"])}',f'msgid_plural {q(src["other"])}',f'msgstr[0] {q(tr["one"])}',f'msgstr[1] {q(tr["other"])}','']
 else:
  out += [f'msgid {q(src.get("other", ""))}',f'msgstr {q(tr.get("other", ""))}','']
(D/'new-strings-reviewed.po').write_text('\n'.join(out)+'\n')
(D/'new-targets.txt').write_text('\n'.join(targets)+'\n')
# Include the five superseding corrections from the first hundred (already reviewed before this batch).
first=json.loads((D/'review-0000-0099.json').read_text())
corrections=[x for x in first['rows'] if x['decision']=='change']
alltargets=targets+[x['target_after'] for x in corrections]
(D/'all-reviewed-targets.txt').write_text('\n'.join(alltargets)+'\n')
# Exact-source terminology candidates from canonical FOSS bank.
terms={}
with Path('tools/swedish-foss-terminology/termbank-flat.csv').open(encoding='utf-8-sig',newline='') as fh:
 for x in csv.DictReader(fh):
  if x.get('source') and x.get('canonical'):terms.setdefault(x['source'].strip(),set()).add(x['canonical'].strip())
hits=[]
for rec in review:
 source_forms=rec['source'] if isinstance(rec['source'],dict) else {'other':rec['source']}
 saved_targets=rec['target_after'] if isinstance(rec['target_after'],dict) else {'other':rec['target_after']}
 for form,src in source_forms.items():
  options=terms.get(src.strip())
  if options:
   target=saved_targets.get(form,'')
   hits.append({'order':rec['order'],'source':src,'target':target,'termbank_targets':sorted(options),'match':target in options})
(D/'terminology-hits-new.json').write_text(json.dumps(hits,ensure_ascii=False,indent=2)+'\n')
# Run svlang independently per target to avoid treating separate UI strings as a single sentence.
sv=[]
for rec in review:
 source_forms=rec['source'] if isinstance(rec['source'],dict) else {'other':rec['source']}
 saved_targets=rec['target_after'] if isinstance(rec['target_after'],dict) else {'other':rec['target_after']}
 for form,target in saved_targets.items():
  cp=subprocess.run(['svlang','--json','check','--text',target],capture_output=True,text=True)
  try: result=json.loads(cp.stdout)
  except Exception: result={'error':cp.stderr or cp.stdout}
  sv.append({'order':rec['order'],'form':form,'source':source_forms.get(form,''),'target':target,'result':result})
(D/'svlang-new.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
summary={'current_rows':len(rows),'previously_reviewed_ids':2623,'new_ids':len(review),'api_readbacks':sum(x.get('api_readback',False) for x in review),'translated_new_forms':len(targets),'empty_targets':sum(not x for x in targets),'exact_termbank_hits':len(hits),'termbank_nonmatches':sum(not x['match'] for x in hits),'svlang_rows':len(sv),'svlang_anglicisms':sum(len(x['result'].get('anglicisms',[])) for x in sv if isinstance(x['result'],dict)),'svlang_writing_issues':sum(len(x['result'].get('writing_issues',[])) for x in sv if isinstance(x['result'],dict))}
(D/'qa-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(summary)
