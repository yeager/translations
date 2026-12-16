import json,re,html,collections
from pathlib import Path
P=Path(__file__).parent
rows=json.loads((P/'live-rows.json').read_text()); addons10=[r for r in rows if r['resource'].endswith(':addons_4_10')]; latest=[r for r in rows if r['resource'].endswith(':addons')]; b11=[r for r in rows if r['resource'].endswith(':addons_4_11')]
fixes=json.loads((P/'review-batch-010-readback.json').read_text())['confirmed'];fmap={f['id']:f for f in fixes}; proposals={p['row']:p for p in json.loads((P/'review-batch-010.json').read_text())}
for r in rows:
 if r['translation_id'] in fmap:r['target_forms']=fmap[r['translation_id']]['readback']
(P/'live-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
base_by_source=collections.defaultdict(list)
for r in latest:base_by_source[r['source_forms'].get('other','')].append(r)
b11_sources={r['source_forms'].get('other','') for r in b11}
out=[]
for i,r in enumerate(addons10,1):
 f=fmap.get(r['translation_id']); proposal=proposals.get(i); src=r['source_forms'].get('other','')
 matches=base_by_source.get(src,[])
 global_row=431+i
 if f: status='readback-confirmed'
 elif matches: status='reused-verified-addons'
 elif src not in b11_sources: status='reviewed-unchanged-manual'
 else: status='awaiting-review-addons-4_11'
 item={'project':'veyon','resource':r['resource'],'global_row':global_row,'resource_row':i,'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source':r['source_forms'],'old_target':f['old'] if f else r['target_forms'],'reviewed_target':f['new'] if f else r['target_forms'],'review_status':status,'row_by_row_reviewed':status not in ('awaiting-review-addons-4_11',),'review_note':('Reused the manually reviewed target from the current Add-ons manual.' if matches else ('Manually reviewed unique text in Veyon Add-ons 4.10.' if src not in b11_sources else 'Exact source is also present in Add-ons 4.11; review is tracked there to avoid duplicate work.'))}
 if f:item['api_readback']=f['readback'];item['review_basis']=f['basis']
 elif matches:item['reference_translation_id']=matches[0]['translation_id']
 out.append(item)
(P/'reviewed-rows-010.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
(P/'review-progress.json').write_text(json.dumps({'project':'Veyon','language':'sv','total_rows':6332,'reviewed_rows':506,'remaining_rows':5826,'row_by_row_review_complete':False,'resources_reviewed':{'o:veyon-solutions:p:veyon:r:addons':431,'o:veyon-solutions:p:veyon:r:addons_4_10':75},'resources_pending_shared_review':{'o:veyon-solutions:p:veyon:r:addons_4_10':259},'api_readback_confirmed_corrections':258,'last_updated':'2026-12-16'},ensure_ascii=False,indent=2)+'\n')
(P/'verified-targets-010.txt').write_text('\n'.join(f"4.10 row {f['row']}: {f['new']['other']}" for f in fixes)+'\n')
tmx=Path('/home/yeager/.codex/worktrees/swedish-tm-review-publish-full/sv-transifex-veyon.tmx'); text=tmx.read_text()
for f in fixes:
 pat=r'(<tu\s+tuid="'+re.escape(f['id'])+r'">)(.*?)(</tu>)';m=re.search(pat,text,re.S)
 if not m:raise SystemExit('TMX TU missing: '+f['id'])
 body=m.group(2); target=html.escape(f['new']['other']).replace('\n','&#10;')
 body,n=re.subn(r'(<tuv\s+xml:lang="sv"><seg>)(.*?)(</seg></tuv>)',lambda mm:mm.group(1)+target+mm.group(3),body,count=1,flags=re.S)
 if n!=1:raise SystemExit('Swedish TU segment missing: '+f['id'])
 text=text[:m.start(2)]+body+text[m.end(2):]
tmx.write_text(text)
(P/'README.md').write_text('''# Veyon Swedish review (2026-12-16)\n\nFresh API inventory confirms 6,332 current rows across nine resources, unchanged since the previous API snapshot. The current 431-row Add-ons manual has been fully reviewed. In Add-ons 4.10, 75 of 334 rows have been manually reviewed or reused from that verified manual; 259 exact-source duplicates are awaiting the Add-ons 4.11 pass to avoid duplicate work. Across completed reviews, 258 targets have been corrected, submitted and confirmed by API readback. The same-value no-op on row 66 is excluded from the count.\n\nReview records are in `reviewed-rows-001.json` through `reviewed-rows-010.json`; coverage is in `review-progress.json`. Verified corrections are maintained in the root TMX `sv-transifex-veyon.tmx` and backed up to `yeager/translations`.\n''')
print('ledger rows',len(out),'reused current',sum(x['review_status']=='reused-verified-addons' for x in out),'unique reviewed',sum(x['review_status'] in ('reviewed-unchanged-manual','readback-confirmed') and x.get('review_basis')!='reuse-reviewed-addons' for x in out),'awaiting 4.11',sum(x['review_status']=='awaiting-review-addons-4_11' for x in out),'API-confirmed updates',len(fixes),'total',258)
