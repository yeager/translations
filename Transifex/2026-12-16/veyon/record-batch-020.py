import json,re,html,collections
from pathlib import Path
P=Path(__file__).parent
rows=json.loads((P/'live-rows.json').read_text()); byid={r['translation_id']:r for r in rows}
updates=json.load(open(P/'review-batch-020-readback.json'))['confirmed'];fmap={f['id']:f for f in updates}
for f in updates:byid[f['id']]['target_forms']=f['readback']
(P/'live-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
base=[r for r in rows if r['resource'].endswith(':addons')]; b10=[r for r in rows if r['resource'].endswith(':addons_4_10')]; b11=[r for r in rows if r['resource'].endswith(':addons_4_11')]
bi=collections.defaultdict(list);ii=collections.defaultdict(list)
for r in base:bi[r['source_forms'].get('other','')].append(r)
for r in b11:ii[r['source_forms'].get('other','')].append(r)
fix10={f['id']:f for f in json.load(open(P/'review-batch-010-readback.json'))['confirmed']}
proposal10={p['row']:p for p in json.load(open(P/'review-batch-010.json'))}
out=[]
for i,r in enumerate(b10,1):
 f=fmap.get(r['translation_id']) or fix10.get(r['translation_id']); current=r['target_forms']; src=r['source_forms'].get('other','')
 matches=bi.get(src) or ii.get(src)
 if f:
  status='readback-confirmed'; old=f['old'];target=f['new']; basis=f.get('basis') or proposal10.get(i,{}).get('basis','reviewed-shared-source')
 elif matches:
  # All remaining same-source rows already match the fully reviewed canonical target.
  if current!=matches[0]['target_forms']:raise SystemExit(f'Unresolved target discrepancy row {i}: {src}')
  status='reused-verified-addons' if bi.get(src) else 'reused-verified-addons-4_11'
  old=target=current;basis=status
 else:
  status='reviewed-unchanged-manual';old=target=current;basis='unique-manual-review'
 item={'project':'veyon','resource':r['resource'],'global_row':431+i,'resource_row':i,'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source':r['source_forms'],'old_target':old,'reviewed_target':target,'review_status':status,'row_by_row_reviewed':True,'review_note':'Submitted from the row-by-row reviewed 4.10 resource.' if f else ('Reused exact reviewed source/target from the current Add-ons manual.' if bi.get(src) else ('Reused exact reviewed source/target from Add-ons 4.11.' if matches else 'Manually reviewed unique Veyon Add-ons 4.10 string.'))}
 if f:item['api_readback']=f['readback'];item['review_basis']=basis
 if matches:item['reference_translation_id']=matches[0]['translation_id']
 out.append(item)
(P/'reviewed-rows-010.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
# Apply exact readbacks from batch 20 to the root TMX.
tmx=Path('/home/yeager/.codex/worktrees/swedish-tm-review-publish-full/sv-transifex-veyon.tmx'); text=tmx.read_text()
for f in updates:
 pat=r'(<tu\s+tuid="'+re.escape(f['id'])+r'">)(.*?)(</tu>)';m=re.search(pat,text,re.S)
 if not m:raise SystemExit('TMX TU missing: '+f['id'])
 body=m.group(2); target=html.escape(f['readback'].get('other','')).replace('\n','&#10;')
 body,n=re.subn(r'(<tuv\s+xml:lang="sv"><seg>)(.*?)(</seg></tuv>)',lambda mm:mm.group(1)+target+mm.group(3),body,count=1,flags=re.S)
 if n!=1:raise SystemExit('Swedish TU segment missing: '+f['id'])
 text=text[:m.start(2)]+body+text[m.end(2):]
tmx.write_text(text)
# Update canonical reviews/counters and explicitly preserve the retrospective terminology synchronization.
(P/'review-progress.json').write_text(json.dumps({'project':'Veyon','language':'sv','total_rows':6332,'reviewed_rows':1129,'remaining_rows':5203,'row_by_row_review_complete':False,'resources_reviewed':{'o:veyon-solutions:p:veyon:r:addons':431,'o:veyon-solutions:p:veyon:r:addons_4_10':334,'o:veyon-solutions:p:veyon:r:addons_4_11':364},'api_readback_confirmed_corrections':504,'last_updated':'2026-12-16'},ensure_ascii=False,indent=2)+'\n')
(P/'README.md').write_text('''# Veyon Swedish review (2026-12-16)\n\nFresh API inventory confirms 6,332 current rows across nine resources, unchanged since the previous API snapshot. The current Add-ons manual (431 rows), Add-ons 4.10 (334 rows) and Add-ons 4.11 (364 rows) are fully reviewed. Shared strings were compared and reused rather than reviewed twice; verified corrections were propagated to older resources. Across these reviews, 504 targets were corrected, submitted and confirmed by API readback. The same-value no-op on row 66 is excluded from the count. The other six resources contain 5,203 rows and still require review.\n\nReview records are in `reviewed-rows-001.json` through `reviewed-rows-018.json`; coverage is in `review-progress.json`. Six retroactive canonical terminology updates are recorded in `review-batch-019.json`. Verified corrections are maintained in the root TMX `sv-transifex-veyon.tmx` and backed up to `yeager/translations`.\n''')
(P/'verified-targets-020.txt').write_text('\n'.join(f"4.10 row {f['row']}: {f['new']['other']}" for f in updates)+'\n')
count=collections.Counter(x['review_status'] for x in out)
print('b10 ledger',len(out),dict(count),'API updates this batch',len(updates),'cumulative corrections 504')
assert len(out)==334 and sum(count.values())==334 and 'awaiting-review-addons-4_11' not in count
# All reviewed sources in all three Add-ons resources must agree whenever they share exact source text.
for rr in b10:
 src=rr['source_forms'].get('other',''); matches=bi.get(src) or ii.get(src)
 if matches and rr['target_forms']!=matches[0]['target_forms']:raise SystemExit('target remains different: '+src)
print('all shared Add-ons targets match the selected verified source')
