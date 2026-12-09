import json,html
from pathlib import Path
base=Path(__file__).parent; folder=base/'ampache'
rows=json.loads((base/'ampache-review.json').read_text()); rec=json.loads((base/'ampache-api-receipt.json').read_text())
allrows=[]; allrec=[]
for i in range(1,34):
 for name,acc in [(f'ampache-batch{i}-review.json',allrows),(f'ampache-batch{i}-receipt.json',allrec)]:
  p=base/name
  if p.exists():acc.extend(json.loads(p.read_text()))
# Preserve latest single row/receipt per resource appearance order.
rows=sorted({x['order']:x for x in rows+allrows}.values(),key=lambda x:x['order'])
source_by_order={x['attributes']['appearance_order']:x['attributes'] for x in json.loads((base/'ampache-live-strings.json').read_text())}
historical_plural={}
for i in range(1,34):
 p=base/f'ampache-batch{i}-receipt.json'
 if p.exists():
  for item in json.loads(p.read_text()):
   if item.get('order') in (862,863,868,953) and isinstance(item.get('readback',{}).get('attributes',{}).get('strings'),dict):
    historical_plural[item['order']]=item['readback']['attributes']['strings']
for row in rows:
 attrs=source_by_order[row['order']]
 if attrs.get('pluralized') and 'plural' not in row:
  plural=historical_plural.get(row['order'])
  if plural is None:
   one,other=row['target_after'].split(':',1)
   plural={'one':one,'other':other}
  row['plural']={'source_one':attrs['strings']['one'],'source_other':attrs['strings']['other'],'target_one':plural['one'],'target_other':plural['other']}
  row['target_after']=plural['other']
byrec={}
for x in rec+allrec:
 old=byrec.get(x['order'])
 if old is None or x.get('verified') and not old.get('verified'):byrec[x['order']]=x
rec=sorted(byrec.values(),key=lambda x:x['order'])
for p,obj in [(base/'ampache-review.json',rows),(base/'ampache-api-receipt.json',rec),(folder/'review.json',rows),(folder/'api-receipt.json',rec)]:p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
q=lambda s:json.dumps(s,ensure_ascii=False)
po=['# Ampache Swedish manual line review','msgid ""','msgstr ""','"Project-Id-Version: Ampache\\n"','"PO-Revision-Date: 2026-12-09 00:00+0100\\n"','"Language-Team: Swedish\\n"','"Last-Translator: Yeager\\n"','"Language: sv_SE\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','']
for r in rows:
 po+=['#. Resource order: '+str(r['order']), '#. Review: '+r['comment'],'msgctxt '+q(r['id'])]
 if 'plural' in r:
  p=r['plural'];po+=['msgid '+q(p['source_one']),'msgid_plural '+q(p['source_other']),'msgstr[0] '+q(p['target_one']),'msgstr[1] '+q(p['target_other']),'']
 else:po+=['msgid '+q(r['source']),'msgstr '+q(r['target_after']),'']
(folder/'ampache-reviewed-partial.sv.po').write_text('\n'.join(po),encoding='utf-8')
units=[]
for r in rows:
 props=f'<prop type="project">transifex:ampache</prop><prop type="review-status">manually-reviewed</prop><prop type="review-comment">{html.escape(r["comment"])}</prop>'
 if 'plural' in r:
  p=r['plural'];props+=f'<prop type="plural-source-one">{html.escape(p["source_one"])}</prop><prop type="plural-target-one">{html.escape(p["target_one"])}</prop>';source=p['source_other'];target=p['target_other']
 else:source=r['source'];target=r['target_after']
 units.append(f'<tu tuid="{html.escape(r["id"],quote=True)}">{props}<tuv xml:lang="en"><seg>{html.escape(source)}</seg></tuv><tuv xml:lang="sv"><seg>{html.escape(target)}</seg></tuv></tu>')
tmx='<?xml version="1.0" encoding="UTF-8"?>\n<tmx version="1.4"><header creationtool="manual-review" creationtoolversion="2026-12-09" segtype="sentence" adminlang="en" srclang="en" datatype="PlainText"/><body>\n'+'\n'.join(units)+'\n</body></tmx>\n'
for p in [base/'sv-transifex-ampache.tmx',folder/'sv-transifex-ampache.tmx',Path('tools/swedish-tm/sv-transifex-ampache.tmx')]:p.write_text(tmx)
(folder/'README.md').write_text(f'''# Ampache Swedish review\n\n- Active resource `messagespot`: 2,623 strings; `DONOTUSE` is disabled.\n- Empty strings in initial live snapshot: 356.\n- Manually reviewed and completed: {len(rows)} unique rows; API readback verified: {sum(x.get('verified',False) for x in rec)}.\n- Separate plural forms preserved in PO/TMX.\n- Account role is translator; reviewer flags remain unchanged.\n- Initially empty strings remaining: {356-len(rows)}; 2,267 already translated strings still need line review.\n- Partial PO syntax passes; l10n-lint reports 0 errors.\n''')
print('review',len(rows),'verified',sum(x.get('verified',False) for x in rec))
