import json,pathlib
p=pathlib.Path(__file__).parent;rows=json.load(open(p/'unmatched-for-review.json'))[440:480]
changes={448:'Välj från lagringsutrymmet',451:'Ange ett tal',464:'Den aktuella assistentuppgiften kunde inte hittas',465:'Fel i assistenten',471:'Ingen senast använda uppgiftstyp är tillgänglig; standardtypen används',474:'Assistenten kunde inte schemalägga uppgiften åt dig',479:'Var %n:e minut',480:'Var %n:e timme'}
out=[]
for pos,r in enumerate(rows,441):
 src=r['source'].get('other','');before=r['target'].get('other','');after=changes.get(pos,before)
 out.append({'position':pos,'source_id':r['source_id'],'translation_id':r['translation_id'],'source':src,'before':before,'after':after,'decision':'corrected' if after!=before else 'reviewed; retained'})
(p/'assistant-batch-0012-review.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
