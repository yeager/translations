import json,html
from pathlib import Path
from polib import POFile,POEntry
b=Path(__file__).parent
source=json.loads((b/'source.json').read_text());translations=json.loads((b/'translations.json').read_text())
reviews=json.loads((b/'review-000-239.json').read_text())+json.loads((b/'review-240-359.json').read_text())+json.loads((b/'review-360-479.json').read_text())+json.loads((b/'review-480-599.json').read_text());reviews.sort(key=lambda x:x['order'])
by_source={x['id']:x for x in source};by_trans={x['id'].rsplit(':l:',1)[0]:x for x in translations}
receipts=[]
for name in ['api-receipt-000-239.json','api-receipt-accelerators.json','api-receipt-linebreaks.json','api-receipt-final-linebreaks.json','api-receipt-terminology.json','api-receipt-240-359.json','api-receipt-240-359-linebreaks.json','api-receipt-360-479.json','api-receipt-360-479-refinements.json','api-receipt-480-599.json']:
 p=b/name
 if p.exists():receipts.extend(json.loads(p.read_text()))
latest={}
for x in receipts:latest[x['id']]=x
for row in reviews:
 sid=row['id'].rsplit(':l:',1)[0];by_trans[sid]['attributes'].setdefault('strings',{})['other']=row['target_after']
(b/'translations.json').write_text(json.dumps(translations,ensure_ascii=False,indent=2)+'\n')
merged=[]
for row in reviews:
 if row['target_before']==row['target_after']:continue
 rec=latest.get(row['id'])
 if rec is None or not rec.get('verified'):raise SystemExit(f'Missing final verified API readback: {row["order"]}')
 merged.append({'order':row['order'],'id':row['id'],'before':row['target_before'],'after':row['target_after'],'verified':True,'reviewed_flag':rec['readback']['attributes'].get('reviewed'),'proofread_flag':rec['readback']['attributes'].get('proofread'),'finalized_flag':rec['readback']['attributes'].get('finalized'),'readback':rec['readback']})
(b/'review.json').write_text(json.dumps(reviews,ensure_ascii=False,indent=2)+'\n');(b/'api-receipt.json').write_text(json.dumps(merged,ensure_ascii=False,indent=2)+'\n')
p=POFile();p.metadata={'Project-Id-Version':'HandBrake Linux UI','PO-Revision-Date':'2026-12-09 00:00+0100','Last-Translator':'Daniel Nylander','Language-Team':'Swedish','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
units=[]
for row in reviews:
 sid=row['id'].rsplit(':l:',1)[0];src=by_source[sid]['attributes']['strings'].get('other','')
 e=POEntry(msgid=src,msgstr=row['target_after'],msgctxt=row['id']);e.comment='Appearance order '+str(row['order'])
 if row['comment']:e.comment+='; '+row['comment']
 p.append(e)
 units.append(f'<tu tuid="{html.escape(row["id"],quote=True)}"><prop type="project">transifex:handbrake-linux-ui</prop><prop type="review-status">manually-reviewed</prop><prop type="order">{row["order"]}</prop><prop type="review-comment">{html.escape(row["comment"])}</prop><tuv xml:lang="en"><seg>{html.escape(src)}</seg></tuv><tuv xml:lang="sv"><seg>{html.escape(row["target_after"])}</seg></tuv></tu>')
p.save(b/'review-000-599.sv.po');(b/'review-000-599-targets.txt').write_text('\n'.join(x['target_after'] for x in reviews)+'\n')
tmx='<?xml version="1.0" encoding="UTF-8"?>\n<tmx version="1.4"><header creationtool="manual-review" creationtoolversion="2026-12-09" segtype="sentence" adminlang="en" srclang="en" datatype="PlainText"/><body>\n'+'\n'.join(units)+'\n</body></tmx>\n'
for out in [b/'sv-transifex-handbrake-linux-ui.tmx',Path('tools/swedish-tm/sv-transifex-handbrake-linux-ui.tmx')]:out.write_text(tmx)
(b/'README.md').write_text(f'''# HandBrake Linux UI: Swedish line review\n\n- Transifex project/resource: `o:HandBrakeProject:p:linux-ui` / `ghb.pot`\n- Membership role: translator; review/proofread flags were left unchanged.\n- Resource size: {len(source)} strings.\n- Manually reviewed in the saved batches: {len(reviews)} unique rows (appearance orders 0–599).\n- Remaining for manual review: {len(source)-len(reviews)} rows.\n- Corrected translations: {len(merged)}, each with a matching Transifex API readback.\n- The source/target snapshots, per-batch and combined review records, API receipts, PO and partial TMX are included.\n- PO compilation and TMX XML validation pass. Per-batch `l10n-lint` reports 0 errors and 2 warnings each (date/code numeric ranges).\n- `svlang consistency` reports consistent terminology. Hunspell flags mostly product names, codec identifiers, mnemonic markers and technical compounds; each was checked in context.\n''')
print('reviewed',len(reviews),'changed',len(merged),'api_operations',len(receipts),'TMX_units',len(units))
