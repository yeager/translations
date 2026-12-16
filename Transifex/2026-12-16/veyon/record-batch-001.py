import json,re,html
from pathlib import Path
P=Path(__file__).parent
rows=json.loads((P/'live-rows.json').read_text()); confirmed=json.loads((P/'review-batch-001-readback.json').read_text())['confirmed']; fixes={x['id']:x for x in confirmed}
addons=[r for r in rows if r['resource'].endswith(':addons')]; global_index={r['resource_string_id']:i+1 for i,r in enumerate(rows)}; resource_index={r['resource_string_id']:i+1 for i,r in enumerate(addons)}
reviewed=[]
for i,r in enumerate(addons[:50],1):
 f=fixes.get(r['translation_id']); current=r['target_forms']
 item={'project':'veyon','resource':r['resource'],'global_row':global_index[r['resource_string_id']],'resource_row':i,'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source':r['source_forms'],'old_target':f['old'] if f else current,'reviewed_target':f['new'] if f else current,'review_status':'readback-confirmed' if f else 'reviewed-unchanged','row_by_row_reviewed':True,'review_note':'Manual English-to-Swedish review with Veyon add-on context, terminology, UI labels and markup checked.'}
 if f:item['api_readback']=f['readback']
 reviewed.append(item)
 # Ensure current snapshot reflects API readback.
 if f:r['target_forms']=f['readback']
(P/'reviewed-rows-001.json').write_text(json.dumps(reviewed,ensure_ascii=False,indent=2)+'\n')
(P/'live-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(P/'review-progress.json').write_text(json.dumps({'project':'Veyon','language':'sv','total_rows':len(rows),'reviewed_rows':50,'remaining_rows':len(rows)-50,'row_by_row_review_complete':False,'resources_reviewed':{'o:veyon-solutions:p:veyon:r:addons':50},'api_readback_confirmed_corrections':len(confirmed),'last_updated':'2026-12-16'},ensure_ascii=False,indent=2)+'\n')
# Update canonical Veyon TMX by stable translation ID without reformatting unrelated entries.
tmx=Path('/home/yeager/.codex/worktrees/swedish-tm-review-publish-full/sv-transifex-veyon.tmx'); text=tmx.read_text()
for f in confirmed:
 pat=r'(<tu\s+tuid="'+re.escape(f['id'])+r'">)(.*?)(</tu>)';m=re.search(pat,text,re.S)
 if not m:raise SystemExit('TMX TU missing: '+f['id'])
 body=m.group(2); target=html.escape(f['new']['other']).replace('\n','&#10;')
 body,n=re.subn(r'(<tuv\s+xml:lang="sv"><seg>)(.*?)(</seg></tuv>)',lambda mm:mm.group(1)+target+mm.group(3),body,count=1,flags=re.S)
 if n!=1:raise SystemExit('Swedish TU segment missing: '+f['id'])
 text=text[:m.start(2)]+body+text[m.end(2):]
tmx.write_text(text)
# Record compact update summary for backup and next turn.
(P/'README.md').write_text(f'''# Veyon Swedish review (2026-12-16)\n\nFresh API inventory confirms 6,332 current rows across nine resources, unchanged since the previous API snapshot. Row-by-row review has started with the 431-row Add-ons manual. The first 50 rows were individually checked; {len(confirmed)} corrections were submitted and confirmed by API readback. The remaining 6,282 rows are pending this row-by-row pass.\n\nReview records are in `reviewed-rows-001.json`; current coverage is in `review-progress.json`. Veyon corrections are maintained in the root TMX `sv-transifex-veyon.tmx` and backed up to `yeager/translations`.\n''')
print('review ledger rows',len(reviewed),'TM updates',len(confirmed),'global rows',reviewed[0]['global_row'],'-',reviewed[-1]['global_row'])
