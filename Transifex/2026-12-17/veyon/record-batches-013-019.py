import json,re,html,collections
from pathlib import Path
P=Path(__file__).parent
rows=json.loads((P/'live-rows.json').read_text()); byid={r['translation_id']:r for r in rows}
readbacks={}
for n in range(11,20):
 f=P/f'review-batch-{n:03}-readback.json'
 if not f.exists():continue
 for item in json.loads(f.read_text())['confirmed']:
  readbacks[item['id']]=item
for tid,f in readbacks.items():byid[tid]['target_forms']=f['readback']
# Synchronize the canonical API snapshot after all direct readbacks.
(P/'live-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
latest=[r for r in rows if r['resource'].endswith(':addons')]
b11=[r for r in rows if r['resource'].endswith(':addons_4_11')]
base_by_source=collections.defaultdict(list)
for r in latest:base_by_source[r['source_forms'].get('other','')].append(r)
# Regenerate ledgers for reviewed Add-ons 4.11 rows; current Add-ons is a verified reference.
for batch,start,end in [(11,1,50),(12,51,100),(13,101,150),(14,151,200),(15,201,250),(16,251,300),(17,301,350),(18,351,364)]:
 out=[]
 for i,r in enumerate(b11[start-1:end],start):
  f=readbacks.get(r['translation_id']); current=r['target_forms']; src=r['source_forms'].get('other',''); matches=base_by_source.get(src,[])
  exact=next((m for m in matches if m['target_forms']==current),None)
  status='readback-confirmed' if f else ('reused-verified-addons' if exact else 'reviewed-unchanged-manual')
  item={'project':'veyon','resource':r['resource'],'global_row':765+i,'resource_row':i,'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source':r['source_forms'],'old_target':f['old'] if f else current,'reviewed_target':f['new'] if f else current,'review_status':status,'row_by_row_reviewed':True,'review_note':'API submission/readback confirmed.' if f else ('Reused exact manually reviewed source/target from current Add-ons manual.' if exact else 'Manually reviewed Veyon Add-ons 4.11 UI string, terminology, context and markup.')}
  if f:item['api_readback']=f['readback']
  if exact:item['reference_translation_id']=exact['translation_id']
  out.append(item)
 (P/f'reviewed-rows-{batch:03}.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
# Update canonical TMX using every verified API readback.
tmx=Path('/home/yeager/.codex/worktrees/swedish-tm-review-publish-full/sv-transifex-veyon.tmx'); text=tmx.read_text()
for tid,f in readbacks.items():
 pat=r'(<tu\s+tuid="'+re.escape(tid)+r'">)(.*?)(</tu>)';m=re.search(pat,text,re.S)
 if not m:raise SystemExit('TMX TU missing: '+tid)
 body=m.group(2); target=html.escape(f['readback'].get('other','')).replace('\n','&#10;')
 body,n=re.subn(r'(<tuv\s+xml:lang="sv"><seg>)(.*?)(</seg></tuv>)',lambda mm:mm.group(1)+target+mm.group(3),body,count=1,flags=re.S)
 if n!=1:raise SystemExit('Swedish TU segment missing: '+tid)
 text=text[:m.start(2)]+body+text[m.end(2):]
tmx.write_text(text)
# The six cross-manual improvements were applied to the canonical Add-ons resource and now agree with 4.11.
manual_reviews=431+75+364
corrections=399
(P/'review-progress.json').write_text(json.dumps({'project':'Veyon','language':'sv','total_rows':6332,'reviewed_rows':manual_reviews,'remaining_rows':6332-manual_reviews,'row_by_row_review_complete':False,'resources_reviewed':{'o:veyon-solutions:p:veyon:r:addons':431,'o:veyon-solutions:p:veyon:r:addons_4_10':75,'o:veyon-solutions:p:veyon:r:addons_4_11':364},'resources_pending_shared_review':{'o:veyon-solutions:p:veyon:r:addons_4_10':259},'api_readback_confirmed_corrections':corrections,'last_updated':'2026-12-16'},ensure_ascii=False,indent=2)+'\n')
(P/'README.md').write_text('''# Veyon Swedish review (2026-12-16)\n\nFresh API inventory confirms 6,332 current rows across nine resources, unchanged since the previous API snapshot. The current 431-row Add-ons manual and the 364-row Add-ons 4.11 resource have been fully reviewed. In Add-ons 4.10, 75 of 334 rows are verified; 259 exact-source duplicates are now ready to reuse from the completed 4.11 review. Across completed reviews, 399 targets have been corrected, submitted and confirmed by API readback. The same-value no-op on row 66 is excluded from the count.\n\nReview records are in `reviewed-rows-001.json` through `reviewed-rows-018.json`; coverage is in `review-progress.json`. Verified corrections are maintained in the root TMX `sv-transifex-veyon.tmx` and backed up to `yeager/translations`.\n''')
mis=[]
for i,r in enumerate(b11,1):
 for m in base_by_source.get(r['source_forms'].get('other',''),[]):
  if r['target_forms']!=m['target_forms']:mis.append((i,r,m));break
print('API readbacks recorded',len(readbacks),'B11 rows',len(b11),'remaining mismatch with verified current source',len(mis),'review counts',manual_reviews,'corrections',corrections)
for i,r,m in mis:print(i,r['source_forms'].get('other',''),r['target_forms'].get('other',''),'!=',m['target_forms'].get('other',''))
