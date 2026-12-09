import json,html
from pathlib import Path
from polib import POFile,POEntry
b=Path(__file__).parent
source=json.loads((b/'source.json').read_text());translations=json.loads((b/'translations.json').read_text())
review_files=['review-000-239.json','review-240-359.json','review-360-479.json','review-480-599.json','review-600-719.json','review-720-806.json']
reviews=[]
for name in review_files:reviews.extend(json.loads((b/name).read_text()))
reviews.sort(key=lambda x:x['order'])
by_source={x['id']:x for x in source};by_trans={x['id'].rsplit(':l:',1)[0]:x for x in translations}
plural_audit={x['order']:x for x in json.loads((b/'plural-audit.json').read_text())}
for row in reviews:
 sid=row['id'].rsplit(':l:',1)[0];attrs=by_source[sid]['attributes']
 if attrs.get('pluralized'):
  aud=plural_audit[row['order']]
  row['plural']={'source_one':aud['source_one'],'source_other':aud['source_other'],'target_before_one':aud['target_before_one'],'target_before_other':aud['target_before_other'],'target_one':aud['target_after_one'],'target_other':aud['target_after_other']}
  row['target_before']=aud['target_before_other'];row['target_after']=aud['target_after_other']
  by_trans[sid]['attributes']['strings']={'one':aud['target_after_one'],'other':aud['target_after_other']}
# Keep every per-batch review record complete, including plural forms.
for name in review_files:
 batch=json.loads((b/name).read_text());by_order={x['order']:x for x in reviews}
 for i,row in enumerate(batch):batch[i]=by_order[row['order']]
 (b/name).write_text(json.dumps(batch,ensure_ascii=False,indent=2)+'\n')
(b/'translations.json').write_text(json.dumps(translations,ensure_ascii=False,indent=2)+'\n')
receipts=[]
for name in ['api-receipt-000-239.json','api-receipt-accelerators.json','api-receipt-linebreaks.json','api-receipt-final-linebreaks.json','api-receipt-terminology.json','api-receipt-240-359.json','api-receipt-240-359-linebreaks.json','api-receipt-360-479.json','api-receipt-360-479-refinements.json','api-receipt-480-599.json','api-receipt-600-719.json','api-receipt-plural-700.json','api-receipt-720-806.json']:
 p=b/name
 if p.exists():receipts.extend(json.loads(p.read_text()))
latest={}
for x in receipts:latest[x['id']]=x
# Replace exported target values with the newest verified API readbacks.
for rid,rec in latest.items():
 sid=rid.rsplit(':l:',1)[0]
 if sid in by_trans and rec.get('readback'):
  by_trans[sid]['attributes']['strings']=rec['readback']['attributes'].get('strings') or {}
(b/'translations.json').write_text(json.dumps(translations,ensure_ascii=False,indent=2)+'\n')
merged=[]
for row in reviews:
 if 'plural' in row:
  changed=row['plural']['target_before_one']!=row['plural']['target_one'] or row['plural']['target_before_other']!=row['plural']['target_other']
 else:changed=row['target_before']!=row['target_after']
 if not changed:continue
 rec=latest.get(row['id'])
 if rec is None or not rec.get('verified'):raise SystemExit(f'Missing final verified API readback: {row["order"]}')
 before={'one':row['plural']['target_before_one'],'other':row['plural']['target_before_other']} if 'plural' in row else row['target_before']
 after={'one':row['plural']['target_one'],'other':row['plural']['target_other']} if 'plural' in row else row['target_after']
 merged.append({'order':row['order'],'id':row['id'],'before':before,'after':after,'verified':True,'reviewed_flag':rec['readback']['attributes'].get('reviewed'),'proofread_flag':rec['readback']['attributes'].get('proofread'),'finalized_flag':rec['readback']['attributes'].get('finalized'),'readback':rec['readback']})
(b/'review.json').write_text(json.dumps(reviews,ensure_ascii=False,indent=2)+'\n');(b/'api-receipt.json').write_text(json.dumps(merged,ensure_ascii=False,indent=2)+'\n')
p=POFile();p.metadata={'Project-Id-Version':'HandBrake Linux UI','PO-Revision-Date':'2026-12-09 00:00+0100','Last-Translator':'Daniel Nylander','Language-Team':'Swedish','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
units=[];target_lines=[]
for row in reviews:
 sid=row['id'].rsplit(':l:',1)[0]
 if 'plural' in row:
  pl=row['plural'];src=pl['source_other'];target=pl['target_other']
  e=POEntry(msgid=pl['source_one'],msgid_plural=pl['source_other'],msgstr_plural={0:pl['target_one'],1:pl['target_other']},msgctxt=row['id'])
  props=f'<prop type="plural-source-one">{html.escape(pl["source_one"])}</prop><prop type="plural-target-one">{html.escape(pl["target_one"])}</prop>'
  target_lines.extend([pl['target_one'],pl['target_other']])
 else:
  src=by_source[sid]['attributes']['strings'].get('other','');target=row['target_after'];e=POEntry(msgid=src,msgstr=target,msgctxt=row['id']);props='';target_lines.append(target)
 e.comment='Appearance order '+str(row['order'])
 if row['comment']:e.comment+='; '+row['comment']
 p.append(e)
 units.append(f'<tu tuid="{html.escape(row["id"],quote=True)}"><prop type="project">transifex:handbrake-linux-ui</prop><prop type="review-status">manually-reviewed</prop><prop type="order">{row["order"]}</prop><prop type="review-comment">{html.escape(row["comment"])}</prop>{props}<tuv xml:lang="en"><seg>{html.escape(src)}</seg></tuv><tuv xml:lang="sv"><seg>{html.escape(target)}</seg></tuv></tu>')
p.save(b/'review-000-719.sv.po');(b/'review-000-719-targets.txt').write_text('\n'.join(target_lines)+'\n')
tmx='<?xml version="1.0" encoding="UTF-8"?>\n<tmx version="1.4"><header creationtool="manual-review" creationtoolversion="2026-12-09" segtype="sentence" adminlang="en" srclang="en" datatype="PlainText"/><body>\n'+'\n'.join(units)+'\n</body></tmx>\n'
for out in [b/'sv-transifex-handbrake-linux-ui.tmx',Path('tools/swedish-tm/sv-transifex-handbrake-linux-ui.tmx')]:out.write_text(tmx)
(b/'README.md').write_text(f'''# HandBrake Linux UI: Swedish line review\n\n- Transifex project/resource: `o:HandBrakeProject:p:linux-ui` / `ghb.pot`\n- Membership role: translator; review/proofread flags were left unchanged.\n- Resource size: {len(source)} strings.\n- Manually reviewed in the saved batches: {len(reviews)} unique rows (appearance orders 0–806).\n- Remaining for manual review: {len(source)-len(reviews)} rows.\n- Corrected translations: {len(merged)}, with matching Transifex API readbacks.\n- Seven plural entries were reviewed with separate `one` and `other` forms in PO/TMX and verified against the API.\n- The source/target snapshots, per-batch and combined review records, API receipts, PO and TMX are included.\n- `msgfmt --check`, TMX XML validation and `svlang consistency` are recorded separately.\n''')
print('reviewed',len(reviews),'changed',len(merged),'api_operations',len(receipts),'plural_rows',len(plural_audit),'TMX_units',len(units))
