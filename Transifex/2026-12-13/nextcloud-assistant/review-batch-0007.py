import json,pathlib,subprocess
p=pathlib.Path(__file__).parent
rows=json.load(open(p/'unmatched-for-review.json'))[240:280]
changes={
 247:'Skicka begäran',
 272:'Om du inte är nöjd med åtgärderna som assistenten vill utföra kan du justera din begäran genom att skicka ett nytt meddelande i stället för att klicka på knappen ”Avbryt”.',
 277:'Assistenten vill utföra känsliga åtgärder åt dig.'
}
out=[]
for pos,r in enumerate(rows,241):
 src=r['source'].get('other',''); before=r['target'].get('other',''); after=changes.get(pos,before)
 out.append({'position':pos,'source_id':r['source_id'],'translation_id':r['translation_id'],'source':src,'before':before,'after':after,'decision':'corrected' if after!=before else 'reviewed; retained'})
(p/'assistant-batch-0007-review.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
