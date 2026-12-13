import json,pathlib
p=pathlib.Path(__file__).parent;rows=json.load(open(p/'unmatched-for-review.json'))[480:520];live=json.load(open(p/'live.json'))
changes={499:'Skapa en bild med AI',503:'Den kan även kontrolleras i assistenten under ”Arbeta med text → Sammanfatta”.',505:'AI-uppgiften för text-till-tal har skickats',507:'AI-uppgiften för att skapa undertexter har skickats',509:'Assistentuppgiften har skickats',518:'Skapa en titel'}
plurals={481:('Var %n dag','Var %n:e dag'),482:('Var %n vecka','Var %n:e vecka'),483:('Var %n månad','Var %n:e månad'),484:('Var %n år','Var %n:e år')}
out=[]
for pos,r in enumerate(rows,481):
 src=r['source'].get('other','');before=r['target'].get('other','');after=changes.get(pos,before)
 x={'position':pos,'source_id':r['source_id'],'translation_id':r['translation_id'],'source':src,'before':before,'after':after,'decision':'corrected' if after!=before else 'reviewed; retained'}
 if pos in plurals:
  full=next(z for z in live if z['source_id']==r['source_id']);x.update(source_one=full['source']['one'],before_one=full['target']['one'],after_one=plurals[pos][0],after=plurals[pos][1],decision='corrected; both plural forms')
 out.append(x)
(p/'assistant-batch-0013-review.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
