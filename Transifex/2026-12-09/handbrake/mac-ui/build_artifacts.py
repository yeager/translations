import json,html
from pathlib import Path
from polib import POFile,POEntry
b=Path(__file__).parent
source=json.loads((b/'source.json').read_text());translations=json.loads((b/'translations.json').read_text())
reviews=[];receipts=[]
for first in range(0,len(source)-1,80):
 last=len(source)-1 if first+80>=len(source)-1 else first+79;review_name=f'review-{first:03d}-{last:03d}.json';receipt_name=f'api-receipt-{first:03d}-{last:03d}.json'
 reviews.extend(json.loads((b/review_name).read_text()));receipts.extend(json.loads((b/receipt_name).read_text()))
reviews.sort(key=lambda x:x['order']);latest={}
for rec in receipts:latest[rec['id']]=rec
bytrans={x['id'].rsplit(':l:',1)[0]:x for x in translations};bysource={x['id']:x for x in source}
for rid,rec in latest.items():
 sid=rid.rsplit(':l:',1)[0]
 if sid in bytrans and rec.get('readback'):
  bytrans[sid]['attributes']['strings']=rec['readback']['attributes'].get('strings') or {}
(b/'translations.json').write_text(json.dumps(translations,ensure_ascii=False,indent=2)+'\n')
merged=[]
for row in reviews:
 if row['target_before']==row['target_after']:continue
 rec=latest.get(row['id'])
 if rec is None or not rec.get('verified'):raise SystemExit(f'Missing final verified API readback: order {row["order"]}')
 merged.append({'order':row['order'],'id':row['id'],'before':row['target_before'],'after':row['target_after'],'verified':True,'reviewed_flag':rec['readback']['attributes'].get('reviewed'),'proofread_flag':rec['readback']['attributes'].get('proofread'),'finalized_flag':rec['readback']['attributes'].get('finalized'),'readback':rec['readback']})
(b/'review.json').write_text(json.dumps(reviews,ensure_ascii=False,indent=2)+'\n');(b/'api-receipt.json').write_text(json.dumps(merged,ensure_ascii=False,indent=2)+'\n')
p=POFile();p.metadata={'Project-Id-Version':'HandBrake Mac UI','PO-Revision-Date':'2026-12-09 00:00+0100','Last-Translator':'Daniel Nylander','Language-Team':'Swedish','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
units=[];target_lines=[]
for row in reviews:
 sid=row['id'].rsplit(':l:',1)[0];src=bysource[sid]['attributes'].get('strings',{}).get('other','');target=row['target_after'];e=POEntry(msgid=src,msgstr=target,msgctxt=row['id']);e.comment='Appearance order '+str(row['order'])
 if row['comment']:e.comment+='; '+row['comment']
 p.append(e);target_lines.append(target);units.append(f'<tu tuid="{html.escape(row["id"],quote=True)}"><prop type="project">transifex:handbrake-mac-ui</prop><prop type="review-status">manually-reviewed</prop><prop type="order">{row["order"]}</prop><prop type="review-comment">{html.escape(row["comment"])}</prop><tuv xml:lang="en"><seg>{html.escape(src)}</seg></tuv><tuv xml:lang="sv"><seg>{html.escape(target)}</seg></tuv></tu>')
p.save(b/'review-0000-1280.sv.po');(b/'review-0000-1280-targets.txt').write_text('\n'.join(target_lines)+'\n')
tmx='<?xml version="1.0" encoding="UTF-8"?>\n<tmx version="1.4"><header creationtool="manual-review" creationtoolversion="2026-12-09" segtype="sentence" adminlang="en" srclang="en" datatype="PlainText"/><body>\n'+'\n'.join(units)+'\n</body></tmx>\n'
for out in [b/'sv-transifex-handbrake-mac-ui.tmx',Path('tools/swedish-tm/sv-transifex-handbrake-mac-ui.tmx')]:out.write_text(tmx)
(b/'README.md').write_text(f'''# HandBrake Mac UI: Swedish line review\n\n- Transifex project/resource: `o:HandBrakeProject:p:mac-ui` / `en.xliff`\n- Membership role: translator; review/proofread flags were left unchanged.\n- Resource size: {len(source)} strings.\n- Manually reviewed: {len(reviews)} unique rows (sequence 0–{len(reviews)-1}).\n- Corrected translations: {len(merged)}, with matching Transifex API readbacks.\n- Source and target snapshots, per-batch and combined review records, API receipts, PO and TMX are included.\n- `msgfmt --check`, TMX XML validation and `svlang consistency` are recorded separately.\n''')
print('reviewed',len(reviews),'changed',len(merged),'api_operations',len(receipts),'TMX_units',len(units))
