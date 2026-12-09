import json,html
from pathlib import Path
root=Path(__file__).parent
live=json.loads((root/'live-current.json').read_text()); fix={2:'Flytta avgränsaren till en annan grupp',23:'Redigera avgränsare',39:'Bokmärken har lästs in på nytt'}
comments={2:'Gör instruktionen idiomatisk på svenska och använder avgränsare konsekvent för separator i radiolistan.',23:'Samordnar termen separator med övriga Radio Tray-rader: avgränsare.',39:'Återger att bokmärken lästs in på nytt, i linje med knappen Läs in bokmärken på nytt.'}
rows=[]; inc=live['included']
for i,r in enumerate(live['data']):
 s=inc[r['relationships']['resource_string']['data']['id']]; before=r['attributes']['strings'].get('other',''); src=s['strings'].get('other',''); after=fix.get(i,before)
 rows.append({'order':i,'id':r['id'],'context':s.get('context'),'source':src,'target_before':before,'target_after':after,'reviewed_on_transifex_before':r['attributes'].get('reviewed',False),'decision':'changed' if before!=after else 'retained','comment':comments.get(i,'Manuellt radgranskad mot källtext och Radio Tray-kontext; befintlig formulering behålls.'),'reviewer_before':r.get('relationships',{}).get('reviewer',{}).get('data'),'datetime_reviewed_before':r['attributes'].get('datetime_reviewed')})
(root/'review.json').write_text(json.dumps({'project':'Radio Tray','project_id':'o:omaciel:p:radiotray','resource':'o:omaciel:p:radiotray:r:tip-po-untitled-pot','rows':rows,'manual_review_count':len(rows)},ensure_ascii=False,indent=2)+'\n')
changes=[{'order':x['order'],'id':x['id'],'source':x['source'],'original_translation':x['target_before'],'translation':x['target_after']} for x in rows if x['target_before']!=x['target_after']]
(root/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
q=lambda x:json.dumps(x,ensure_ascii=False)
po=['# Radio Tray Swedish row review','msgid ""','msgstr ""','"Project-Id-Version: Radio Tray\\n"','"PO-Revision-Date: 2026-12-09 00:00+0000\\n"','"Last-Translator: Swedish translation review\\n"','"Language-Team: Swedish\\n"','"Language: sv\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','']
for x in rows:po+=['#. Context: '+str(x['context']),'#. Transifex-ID: '+x['id'],'msgctxt '+q(x['id']),'msgid '+q(x['source']),'msgstr '+q(x['target_after']),'']
(root/'radiotray-reviewed.sv.po').write_text('\n'.join(po),encoding='utf-8')
(root/'targets.txt').write_text('\n'.join(x['target_after'] for x in rows)+'\n',encoding='utf-8')
tus=[]
for x in rows:tus.append('  <tu tuid="'+html.escape(x['id'],quote=True)+'"><prop type="project">transifex:radiotray</prop><prop type="context">'+html.escape(str(x['context']))+'</prop><prop type="review-status">manually-reviewed</prop><tuv xml:lang="en"><seg>'+html.escape(x['source'])+'</seg></tuv><tuv xml:lang="sv"><seg>'+html.escape(x['target_after'])+'</seg></tuv></tu>')
(root/'sv-transifex-radiotray.tmx').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<tmx version="1.4"><header creationtool="manual-review" creationtoolversion="2026-12-09" segtype="sentence" adminlang="en" srclang="en" datatype="PlainText"/><body>\n'+'\n'.join(tus)+'\n</body></tmx>\n')
print('reviewed',len(rows),'changes',len(changes),'all pre-existing Transifex reviewed flags',all(x['reviewed_on_transifex_before'] for x in rows))
