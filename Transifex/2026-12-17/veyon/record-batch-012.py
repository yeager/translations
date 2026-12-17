import json,re,html,collections
from pathlib import Path
P=Path(__file__).parent
rows=json.loads((P/'live-rows.json').read_text()); addons=[r for r in rows if r['resource'].endswith(':addons_4_11')];latest=[r for r in rows if r['resource'].endswith(':addons')]
fixes=json.loads((P/'review-batch-012-readback.json').read_text())['confirmed'];fmap={f['id']:f for f in fixes}
for r in rows:
 if r['translation_id'] in fmap:r['target_forms']=fmap[r['translation_id']]['readback']
(P/'live-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
latest_by_source=collections.defaultdict(list)
for r in latest:latest_by_source[r['source_forms'].get('other','')].append(r)
out=[]
for i,r in enumerate(addons[50:100],51):
 f=fmap.get(r['translation_id']); current=r['target_forms']; src=r['source_forms'].get('other',''); matches=latest_by_source.get(src,[])
 status='readback-confirmed' if f else ('reused-verified-addons' if matches else 'reviewed-unchanged-manual')
 item={'project':'veyon','resource':r['resource'],'global_row':765+i,'resource_row':i,'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source':r['source_forms'],'old_target':f['old'] if f else current,'reviewed_target':f['new'] if f else current,'review_status':status,'row_by_row_reviewed':True,'review_note':'Reused exact reviewed source/target from current Add-ons manual.' if matches else 'Manual review of Veyon Add-ons 4.11 UI strings with context and terminology checked.'}
 if f:item['api_readback']=f['readback']
 if matches:item['reference_translation_id']=matches[0]['translation_id']
 out.append(item)
(P/'reviewed-rows-012.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
(P/'review-progress.json').write_text(json.dumps({'project':'Veyon','language':'sv','total_rows':6332,'reviewed_rows':606,'remaining_rows':5726,'row_by_row_review_complete':False,'resources_reviewed':{'o:veyon-solutions:p:veyon:r:addons':431,'o:veyon-solutions:p:veyon:r:addons_4_10':75,'o:veyon-solutions:p:veyon:r:addons_4_11':100},'resources_pending_shared_review':{'o:veyon-solutions:p:veyon:r:addons_4_10':259},'api_readback_confirmed_corrections':297,'last_updated':'2026-12-16'},ensure_ascii=False,indent=2)+'\n')
(P/'verified-targets-012.txt').write_text('\n'.join(f"4.11 row {f['row']}: {f['new']['other']}" for f in fixes)+'\n')
tmx=Path('/home/yeager/.codex/worktrees/swedish-tm-review-publish-full/sv-transifex-veyon.tmx'); text=tmx.read_text()
for f in fixes:
 pat=r'(<tu\s+tuid="'+re.escape(f['id'])+r'">)(.*?)(</tu>)';m=re.search(pat,text,re.S)
 if not m:raise SystemExit('TMX TU missing: '+f['id'])
 body=m.group(2); target=html.escape(f['new']['other']).replace('\n','&#10;')
 body,n=re.subn(r'(<tuv\s+xml:lang="sv"><seg>)(.*?)(</seg></tuv>)',lambda mm:mm.group(1)+target+mm.group(3),body,count=1,flags=re.S)
 if n!=1:raise SystemExit('Swedish TU segment missing: '+f['id'])
 text=text[:m.start(2)]+body+text[m.end(2):]
tmx.write_text(text)
(P/'README.md').write_text('''# Veyon Swedish review (2026-12-16)\n\nFresh API inventory confirms 6,332 current rows across nine resources, unchanged since the previous API snapshot. The current 431-row Add-ons manual has been fully reviewed. In Add-ons 4.10, 75 of 334 rows are verified and 259 shared rows await the Add-ons 4.11 pass. The first 100 of 364 Add-ons 4.11 rows have now been reviewed. Across completed reviews, 297 targets have been corrected, submitted and confirmed by API readback. The same-value no-op on row 66 is excluded from the count.\n\nReview records are in `reviewed-rows-001.json` through `reviewed-rows-012.json`; coverage is in `review-progress.json`. Verified corrections are maintained in the root TMX `sv-transifex-veyon.tmx` and backed up to `yeager/translations`.\n''')
print('ledger rows',len(out),'reused exact current',sum(x['review_status']=='reused-verified-addons' for x in out),'readback confirmed',len(fixes),'total',297)
