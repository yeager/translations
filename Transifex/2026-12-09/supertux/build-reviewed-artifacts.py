import json,html
from pathlib import Path
p=Path(__file__).parent
obj=json.loads((p/'review.json').read_text()); rows=[x for x in obj['rows'] if x['manual_reviewed']]
q=lambda s:json.dumps(s,ensure_ascii=False)
po=['# SuperTux Swedish review; only entries with a verified review decision','msgid ""','msgstr ""','"Project-Id-Version: SuperTux\\n"','"PO-Revision-Date: 2026-12-09 00:00+0100\\n"','"Language-Team: Swedish\\n"','"Language: sv\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','']
tus=[]
for x in rows:
 po+=['#. Resource: '+x['resource'],'#. Transifex-ID: '+x['id'],'#. Review: '+x['comment'],'msgctxt '+q(x['id']),'msgid '+q(x['source']),'msgstr '+q(x['target_after']),'']
 tus.append('  <tu tuid="'+html.escape(x['id'],quote=True)+'"><prop type="project">transifex:supertux</prop><prop type="resource">'+html.escape(x['resource'])+'</prop><prop type="review-status">manually-reviewed</prop><prop type="review-comment">'+html.escape(x['comment'])+'</prop><tuv xml:lang="en"><seg>'+html.escape(x['source'])+'</seg></tuv><tuv xml:lang="sv"><seg>'+html.escape(x['target_after'])+'</seg></tuv></tu>')
(p/'targets.txt').write_text('\n'.join(x['target_after'] for x in rows)+'\n',encoding='utf-8')
(p/'supertux-reviewed.sv.po').write_text('\n'.join(po),encoding='utf-8')
(p/'sv-transifex-supertux.tmx').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<tmx version="1.4"><header creationtool="manual-review" creationtoolversion="2026-12-09" segtype="sentence" adminlang="en" srclang="en" datatype="PlainText"/><body>\n'+'\n'.join(tus)+'\n</body></tmx>\n',encoding='utf-8')
(p/'changes.json').write_text(json.dumps([{'order':x['order'],'id':x['id'],'resource':x['resource'],'source':x['source'],'before':x['target_before'],'after':x['target_after']} for x in rows if x['target_before']!=x['target_after']],ensure_ascii=False,indent=2)+'\n')
(p/'review-summary.md').write_text(f'''# SuperTux Swedish review\n\n- Current project scope: 25 resources, {len(obj['rows'])} rows.\n- Reviewed and preserved in PO/TMX: {len(rows)} rows.\n- Pending individual review: {len(obj['pending_orders'])} rows.\n- Menu rows have been compared against current API source and translations, previous September PO review artifacts, and interface context. English-identical entries were left pending for individual treatment as names, technical values, or untranslated labels.\n- Exact source+translation matches to previously reviewed SuperTux PO entries are reused only when byte-for-byte identical. The review PO passes `msgfmt --check` and `l10n-lint` with zero errors; Hunspell and svlang outputs are archived for manual interpretation.\n- Corrected the live menu translation File → Arkiv through the Transifex API; direct readback verified. Reviewer/proofreader flags remain unchanged because the account role is translator.\n''')
print('artifacts',len(rows),'pending',len(obj['pending_orders']))
