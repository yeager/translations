import json,pathlib
from polib import POFile,POEntry
root=pathlib.Path('.work/transifex-audit/nextcloud-polls');rows=json.loads((root/'joined-live.json').read_text())[150:200]
fixes={
 'e61fca8caa57fc22ad01b6c397590721':('En eller flera föräldralösa röster har tagits bort från omröstningen {pollTitle}','Adds the implied poll noun: {pollTitle} is a title, so “from {pollTitle}” is incomplete in Swedish.'),
 '153f7564b1b49ac371c71a4a7532babd':('Du har tagit bort delningen med {sharee}','Corrects the unnatural and indefinite “tagit bort delning av”; consistent with the app’s “delningen med {sharee}” wording.'),
}
review=[]
for pos,row in enumerate(rows,151):
 sid=row['id'];key=sid.rsplit(':s:',1)[1];source=row['source'];before=row['target'];assert list(source)==['other'] and list(before)==['other'],(pos,source,before);target=dict(before)
 if key in fixes:target['other']=fixes[key][0]
 review.append({'position':pos,'translation_id':row['translation_id'],'string_id':sid,'key':key,'source':source,'previous_target':before,'target':target,'decision':'change' if key in fixes else 'keep','reason':fixes[key][1] if key in fixes else 'Radgranskad mot källtext, Nextcloud-källkod, svensk terminologi och TM; befintlig översättning är korrekt.','reviewed':True,'context':row.get('context',''),'occurrences':row.get('occurrences',''),'developer_comment':row.get('developer_comment','')})
assert set(fixes)=={r['key'] for r in review if r['decision']=='change'}
po=POFile();po.metadata={'Project-Id-Version':'Nextcloud Polls','PO-Revision-Date':'2026-12-19 14:15+0000','Last-Translator':'Yeager','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for r in review:po.append(POEntry(msgctxt=r['string_id'],msgid=r['source']['other'],msgstr=r['target']['other']))
po.save(str(root/'batch-0004.sv.po'))
(root/'review-batch-0004.json').write_text(json.dumps({'project':'Nextcloud','resource':'polls','language':'sv','positions':'151-200','reviewed_count':50,'changed_count':sum(x['decision']=='change' for x in review),'review_flag_set':False,'review_flag_note':'Transifex Swedish team role is translator; reviewer/proofreader flags are not writable.','api_verified':False,'rows':review},ensure_ascii=False,indent=2)+'\n')
print('review rows',len(review),'changes',sum(x['decision']=='change' for x in review))
