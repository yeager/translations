import json,pathlib
from polib import POFile,POEntry
root=pathlib.Path('.work/transifex-audit/nextcloud-polls');rows=json.loads((root/'joined-live.json').read_text())[200:250]
fixes={
 'ee8ffc716ba8599dbab9bf34a2cd395c':('En omröstningsapp i stil med Doodle/DuD-Poll, med åtkomstbegränsning för medlemmar och utvalda grupper eller användare samt möjlighet att dölja omröstningar eller göra dem offentliga.','Corrects the singular adjective list: hidden/public describe polls. The revised Swedish wording makes the access and visibility options clear.'),
 '1eb2b5f05ce245bbb6c92b879997ddee':('Skicka bekräftelsemejl','The action sends e-mail; “bekräftelsemeddelanden” is too broad.'),
 'dc88e6fdf55d97a9a8234dbde5903cae':('Resultat av skickade bekräftelsemejl','The result concerns e-mails sent by the action; “bekräftelsemeddelanden” is too broad.'),
}
review=[]
for pos,row in enumerate(rows,201):
 sid=row['id'];key=sid.rsplit(':s:',1)[1];source=row['source'];before=row['target'];assert set(source)==set(before),(pos,source,before);target=dict(before)
 if key in fixes:target['other']=fixes[key][0]
 review.append({'position':pos,'translation_id':row['translation_id'],'string_id':sid,'key':key,'source':source,'previous_target':before,'target':target,'decision':'change' if key in fixes else 'keep','reason':fixes[key][1] if key in fixes else 'Radgranskad mot källtext, Nextcloud-källkod, svensk terminologi och TM; befintlig översättning är korrekt.','reviewed':True,'context':row.get('context',''),'occurrences':row.get('occurrences',''),'developer_comment':row.get('developer_comment','')})
assert set(fixes)=={r['key'] for r in review if r['decision']=='change'}
po=POFile();po.metadata={'Project-Id-Version':'Nextcloud Polls','PO-Revision-Date':'2026-12-19 14:30+0000','Last-Translator':'Yeager','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for r in review:
 if set(r['source'])=={'one','other'}:
  po.append(POEntry(msgctxt=r['string_id'],msgid=r['source']['one'],msgid_plural=r['source']['other'],msgstr_plural={0:r['target']['one'],1:r['target']['other']}))
 else:po.append(POEntry(msgctxt=r['string_id'],msgid=r['source']['other'],msgstr=r['target']['other']))
po.save(str(root/'batch-0005.sv.po'))
(root/'review-batch-0005.json').write_text(json.dumps({'project':'Nextcloud','resource':'polls','language':'sv','positions':'201-250','reviewed_count':50,'form_count':sum(len(x['target']) for x in review),'changed_count':sum(x['decision']=='change' for x in review),'review_flag_set':False,'review_flag_note':'Transifex Swedish team role is translator; reviewer/proofreader flags are not writable.','api_verified':False,'rows':review},ensure_ascii=False,indent=2)+'\n')
print('review rows',len(review),'changes',sum(x['decision']=='change' for x in review))
