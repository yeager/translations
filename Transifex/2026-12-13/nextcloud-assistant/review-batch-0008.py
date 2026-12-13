import json,pathlib
p=pathlib.Path(__file__).parent; rows=json.load(open(p/'unmatched-for-review.json'))[280:320]
changes={290:'Det gick inte att kontrollera om sessionen håller på att generera ett svar.',296:'Det gick inte att ta bort konversationerna.',302:'Begäran om en ny konversation gav ett ogiltigt svar.',313:'Instruktion: {prompt}'}
out=[]
for pos,r in enumerate(rows,281):
 src=r['source'].get('other',''); before=r['target'].get('other',''); after=changes.get(pos,before)
 out.append({'position':pos,'source_id':r['source_id'],'translation_id':r['translation_id'],'source':src,'before':before,'after':after,'decision':'corrected' if after!=before else 'reviewed; retained'})
(p/'assistant-batch-0008-review.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
