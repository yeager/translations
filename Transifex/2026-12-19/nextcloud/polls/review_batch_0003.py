import json,pathlib
from polib import POFile, POEntry
root=pathlib.Path('.work/transifex-audit/nextcloud-polls')
rows=json.loads((root/'joined-live.json').read_text())[100:150]
fixes={
 '41c5a5a1aebe43eb05a050ccf44d1d55':('Du har skapat omröstningen {pollTitle}','PollEvent::ADD is the creation event; “skapat” is idiomatic Swedish for adding a newly created poll.'),
 'b67071341a1c1fe36725f97dab1497ba':('{actor} har skapat omröstningen {pollTitle}','PollEvent::ADD is the creation event; “skapat” is idiomatic Swedish for adding a newly created poll.'),
 'fdd00c07e0bf1799e3b37ca85c88b76a':('Du har ändrat inställningarna för omröstningen {pollTitle}','User-facing “settings” is more natural than “configuration” in this activity message.'),
 'ad471f8b55517f3d9022f2364853b32d':('{actor} har ändrat inställningarna för omröstningen {pollTitle}','User-facing “settings” is more natural than “configuration” in this activity message.'),
 '7e41b4025ec2441025522ba83f7a281f':('Du har ändrat inställningarna','User-facing “settings” is more natural than “configuration” in this activity message.'),
 '01816bb5a9634a5a0b58de942a47d033':('{actor} har ändrat inställningarna','User-facing “settings” is more natural than “configuration” in this activity message.'),
 '4d17274288cb85bfd349183e00f1c84e':('Du har arkiverat den här omröstningen','Consistent and natural Swedish demonstrative, matching other “this poll” strings.'),
 '5d86fb23cc9ff51ba0a0fb0e0a4e1b12':('{actor} har arkiverat den här omröstningen','Consistent and natural Swedish demonstrative, matching other “this poll” strings.'),
 '0cf6828cdfdc9f0f1c87d402eb7e0176':('Den här omröstningen har stängts','Consistent and natural Swedish demonstrative, matching other “this poll” strings; source has no terminal period.'),
 '3684ad153c2fe0240e647048699d6af4':('Du har stängt omröstningen ”{pollTitle}”','Swedish quotation marks for the poll title.'),
 'b541f987460ecdbde28075b740128276':('{actor} har stängt omröstningen ”{pollTitle}”','Swedish quotation marks for the poll title.'),
 '11bda490d70b900bb492dc54a65a4223':('Du har stängt den här omröstningen','Consistent and natural Swedish demonstrative, matching other “this poll” strings.'),
 'c27b64b22d962cad983343212694e8d7':('{actor} har stängt den här omröstningen','Restores the source demonstrative “this” and matches the Swedish wording used elsewhere.'),
 '8b0f6a03a09467c7e45a5986151dc476':('Du har ändrat omröstningens ägare','More natural Swedish genitive construction.'),
 'cd11fdbb4d4051a2ed7a1ec6bfe1453f':('{actor} har ändrat omröstningens ägare','More natural Swedish genitive construction.'),
 '5e196266ea391803bac4c59ba47dc164':('Du har ändrat ordningen på alternativen i omröstningen {pollTitle}','Idiomatic Swedish and consistent phrasing for reordering poll options.'),
 'a88c9baf40db6ef971bef3084d3bb99a':('{actor} har ändrat ordningen på alternativen i omröstningen {pollTitle}','Idiomatic Swedish and consistent phrasing for reordering poll options.'),
 'a264d5c9932bbb7d11cfd28a3e282fb0':('Du har ändrat ordningen på alternativen','Adds the definite form required by natural Swedish.'),
 '358abd39b29ccad988aaf8649b5b0f09':('E-postadressen för {sharee} har ändrats','Adds the definite article required in Swedish.'),
 'f21ae2a503cee3ed95720229f31564a2':('Du har ändrat ditt namn','More explicit and idiomatic than “bytt namn”.'),
 '1a27a664bb3b1c2a95f95b55766aae80':('{sharee} har ändrat namnet','Preserves the source object “the name”; avoids implying the person changed their own name.'),
 'ab7bf2ca922b812225c840b4317961a9':('Du har ändrat delningstypen','Adds the definite article required by the English “the share type”.'),
 '94321e87f6a05b72b3cb33c2327181f9':('Du har ändrat registreringsbegränsningarna för den offentliga delningen med etiketten {sharee}','“Constraints” means restrictions here; “begränsningar” is more accurate than “villkor”.'),
 'cdc72356a7d92305829ff8c3f88b9faf':('{actor} har ändrat registreringsbegränsningarna för den offentliga delningen med etiketten {sharee}','“Constraints” means restrictions here; “begränsningar” is more accurate than “villkor”.'),
 'd5fe8cbe7d23e5600f429d2b6012168b':('{sharee} har registrerat sig','Corrects passive voice: the source says that {sharee} registered.'),
}
review=[]
for pos,row in enumerate(rows,101):
 sid=row['id'];key=sid.rsplit(':s:',1)[1];source=row['source'];before=row['target'];assert list(source)==['other'] and list(before)==['other'],(pos,source,before)
 target=dict(before)
 if key in fixes:target['other']=fixes[key][0]
 review.append({'position':pos,'translation_id':row['translation_id'],'string_id':sid,'key':key,'source':source,'previous_target':before,'target':target,'decision':'change' if key in fixes else 'keep','reason':fixes[key][1] if key in fixes else 'Radgranskad mot källtext, Nextcloud-källkod, svensk terminologi och TM; befintlig översättning är korrekt.','reviewed':True,'context':row.get('context',''),'occurrences':row.get('occurrences',''),'developer_comment':row.get('developer_comment','')})
assert set(fixes)=={r['key'] for r in review if r['decision']=='change'}
po=POFile();po.metadata={'Project-Id-Version':'Nextcloud Polls','PO-Revision-Date':'2026-12-19 13:30+0000','Last-Translator':'Yeager','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for r in review:po.append(POEntry(msgctxt=r['string_id'],msgid=r['source']['other'],msgstr=r['target']['other']))
po.save(str(root/'batch-0003.sv.po'))
(root/'review-batch-0003.json').write_text(json.dumps({'project':'Nextcloud','resource':'polls','language':'sv','positions':'101-150','reviewed_count':len(review),'changed_count':sum(x['decision']=='change' for x in review),'review_flag_set':False,'review_flag_note':'Transifex Swedish team role is translator; reviewer/proofreader flags are not writable.','api_verified':False,'rows':review},ensure_ascii=False,indent=2)+'\n')
print('review rows',len(review),'changes',sum(x['decision']=='change' for x in review))
