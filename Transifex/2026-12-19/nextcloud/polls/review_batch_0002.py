import json, pathlib
from polib import POFile, POEntry
root = pathlib.Path('.work/transifex-audit/nextcloud-polls')
rows = json.loads((root / 'joined-live.json').read_text())[50:100]
fixes = {
    'fc7663df001ea995ebcd0f1b75216aa4': ('{actor} har tagit över din omröstning ”%s” och är nu dess ägare.', 'Svenska citattecken och naturligare ägarskapsformulering.'),
    'e59bea6658bbc96c9f372507ff115b34': ('{actor} överförde din omröstning ”%s” till {newOwner}. Du är inte längre ägare.', 'Svenska citattecken; korrigerade den onaturliga formuleringen ”nu inte längre omröstningens ägare”.'),
    '7520b67ee47e6a39514800eb8535261c': ('{actor} har tagit bort din omröstning ”%s”.', 'Svenska citattecken i omröstningens namn.'),
    'b8c4710517296b735ee006de4190c72c': ('{actor} arkiverade din omröstning ”%s”.', 'Svenska citattecken i omröstningens namn.'),
    '553be3039773238c0c98cadb18dc67b6': ('404 – Omröstningen hittades inte', 'Lade till bestämd artikel och svensk typografisk tankstreckssättning.'),
    '491e6887a0efc754a9471e76cd60eafc': ('Den här omröstningen finns inte längre.', 'Naturligare svensk formulering.'),
    '656316c5a5c4941445b911d3c4e90c32': ('Du saknar åtkomst till den här omröstningen. Kontakta %s om du tror att det är ett misstag.', 'Naturligare och tydligare formulering av åtkomst och fel.'),
    'b168e3fcbb99204bc34232c8a3ea6e40': ('Du har återställt en kommentar i omröstningen {pollTitle}', 'Kommentaren återställs i omröstningen; ”från omröstningen” ändrar relationen.'),
    '9fd64aeb3d9d76d428f9562c357f22be': ('{actor} har återställt en kommentar i omröstningen {pollTitle}', 'Kommentaren återställs i omröstningen; ”från omröstningen” ändrar relationen.'),
    'ac09f65dae9b6b1708b5372e3a5726cf': ('Du har återkallat bekräftelsen för alternativet {optionTitle} i omröstningen {pollTitle}', 'Källkodens UNCONFIRM-händelse innebär att bekräftelsen återkallas.'),
    'fe03093fba1c7476a424eb4a2059d3c7': ('{actor} har återkallat bekräftelsen för alternativet {optionTitle} i omröstningen {pollTitle}', 'Källkodens UNCONFIRM-händelse innebär att bekräftelsen återkallas.'),
    '1727cada841fd84d238c3914a2c7973d': ('Du har återkallat bekräftelsen för alternativet {optionTitle}', 'Källkodens UNCONFIRM-händelse innebär att bekräftelsen återkallas.'),
    '620dfe68ccc811deddc1af2fc60b6691': ('{actor} har återkallat bekräftelsen för alternativet {optionTitle}', 'Källkodens UNCONFIRM-händelse innebär att bekräftelsen återkallas.'),
}
review=[]
for pos, row in enumerate(rows, 51):
    sid=row['id']; key=sid.rsplit(':s:',1)[1]
    source=row['source']; before=row['target']; assert list(source)==['other'] and list(before)==['other'], (pos, source, before)
    target=dict(before)
    if key in fixes: target['other']=fixes[key][0]
    review.append({'position':pos,'translation_id':row['translation_id'],'string_id':sid,'key':key,'source':source,'previous_target':before,'target':target,'decision':'change' if key in fixes else 'keep','reason':fixes[key][1] if key in fixes else 'Radgranskad mot källtext, teknisk kontext, termer och TM; befintlig svenska är korrekt.','reviewed':True,'context':row.get('context',''),'occurrences':row.get('occurrences',''),'developer_comment':row.get('developer_comment','')})
assert set(fixes)=={r['key'] for r in review if r['decision']=='change'}
po=POFile();po.metadata={'Project-Id-Version':'Nextcloud Polls','PO-Revision-Date':'2026-12-19 13:15+0000','Last-Translator':'Yeager','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for r in review:
    e=POEntry(msgctxt=r['string_id'],msgid=r['source']['other'],msgstr=r['target']['other']);po.append(e)
po.save(str(root/'batch-0002.sv.po'))
(root/'review-batch-0002.json').write_text(json.dumps({'project':'Nextcloud','resource':'polls','language':'sv','positions':'51-100','reviewed_count':len(review),'changed_count':sum(x['decision']=='change' for x in review),'review_flag_set':False,'review_flag_note':'Transifex Swedish team role is translator; approval/review flag cannot be set with this account.','api_verified':False,'rows':review},ensure_ascii=False,indent=2)+'\n')
print('review rows',len(review),'changes',sum(x['decision']=='change' for x in review),'PO',root/'batch-0002.sv.po')
