import json,re,html
from pathlib import Path
P=Path(__file__).parent
rows=json.loads((P/'live-rows.json').read_text()); fixes=json.loads((P/'review-batch-002-readback.json').read_text())['confirmed'];fmap={f['id']:f for f in fixes};addons=[r for r in rows if r['resource'].endswith(':addons')]
for r in rows:
 if r['translation_id'] in fmap:r['target_forms']=fmap[r['translation_id']]['readback']
(P/'live-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
prior=json.loads((P/'reviewed-rows-001.json').read_text()); out=[]
for i,r in enumerate(addons[50:100],51):
 f=fmap.get(r['translation_id']); current=r['target_forms']; nochange=bool(f and f['old']==f['new'])
 item={'project':'veyon','resource':r['resource'],'global_row':50+i,'resource_row':i,'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source':r['source_forms'],'old_target':f['old'] if f else current,'reviewed_target':f['new'] if f else current,'review_status':'reviewed-unchanged' if not f or nochange else 'readback-confirmed','row_by_row_reviewed':True,'review_note':'Manual English-to-Swedish review with Veyon add-on context, terminology, UI labels and markup checked.'}
 if f:item['api_readback']=f['readback'];item['api_patch_no_value_change']=nochange
 out.append(item)
(P/'reviewed-rows-002.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
num_changes=sum(f['old']!=f['new'] for f in fixes)
(P/'review-progress.json').write_text(json.dumps({'project':'Veyon','language':'sv','total_rows':len(rows),'reviewed_rows':100,'remaining_rows':len(rows)-100,'row_by_row_review_complete':False,'resources_reviewed':{'o:veyon-solutions:p:veyon:r:addons':100},'api_readback_confirmed_corrections':19+num_changes,'last_updated':'2026-12-16'},ensure_ascii=False,indent=2)+'\n')
(P/'verified-targets-002.txt').write_text('\n'.join(f"{f['row']}: {f['new']['other']}" for f in fixes if f['old']!=f['new'])+'\n')
# Update canonical Veyon TMX only for actual target changes; unchanged row 66 is omitted.
tmx=Path('/home/yeager/.codex/worktrees/swedish-tm-review-publish-full/sv-transifex-veyon.tmx'); text=tmx.read_text()
for f in fixes:
 if f['old']==f['new']:continue
 pat=r'(<tu\s+tuid="'+re.escape(f['id'])+r'">)(.*?)(</tu>)';m=re.search(pat,text,re.S)
 if not m:raise SystemExit('TMX TU missing: '+f['id'])
 body=m.group(2); target=html.escape(f['new']['other']).replace('\n','&#10;')
 body,n=re.subn(r'(<tuv\s+xml:lang="sv"><seg>)(.*?)(</seg></tuv>)',lambda mm:mm.group(1)+target+mm.group(3),body,count=1,flags=re.S)
 if n!=1:raise SystemExit('Swedish TU segment missing: '+f['id'])
 text=text[:m.start(2)]+body+text[m.end(2):]
tmx.write_text(text)
# Update review summary.
changes=19+num_changes
(P/'README.md').write_text(f'''# Veyon Swedish review (2026-12-16)\n\nFresh API inventory confirms 6,332 current rows across nine resources, unchanged since the previous API snapshot. Row-by-row review has covered the first 100 rows of the 431-row Add-ons manual. {changes} distinct targets were corrected, submitted and confirmed by API readback. A same-value API no-op on row 66 is recorded as unchanged and excluded from the count. The remaining 6,232 rows are pending this row-by-row pass.\n\nReview records are in `reviewed-rows-001.json` and `reviewed-rows-002.json`; coverage is in `review-progress.json`. Verified corrections are maintained in the root TMX `sv-transifex-veyon.tmx` and backed up to `yeager/translations`.\n''')
print('review ledger rows',len(out),'actual target changes',changes,'no-op',sum(f['old']==f['new'] for f in fixes))
