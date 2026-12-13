import json,pathlib
p=pathlib.Path(__file__).parent;rows=json.load(open(p/'unmatched-for-review.json'))[520:526];changes={524:'Den kan även kontrolleras i assistenten under ”Arbeta med ljud → Skapa tal”.',526:'Den kan även kontrolleras i assistenten under ”Arbeta med ljud → Transkribera ljud”.'};out=[]
for pos,r in enumerate(rows,521):
 src=r['source'].get('other','');before=r['target'].get('other','');after=changes.get(pos,before)
 out.append({'position':pos,'source_id':r['source_id'],'translation_id':r['translation_id'],'source':src,'before':before,'after':after,'decision':'corrected' if after!=before else 'reviewed; retained'})
(p/'assistant-batch-0014-review.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
