import json,pathlib
p=pathlib.Path(__file__).parent;rows=json.load(open(p/'unmatched-for-review.json'))[320:360]
changes={326:'Utdata som visas här genereras av AI. Se till att alltid kontrollera den.',348:'Det tar längre tid än väntat att börja generera ett svar i chatten. Kontakta administratören för att kontrollera att assistenten är rätt konfigurerad.',360:'Kan du ge mig en resväg från München till Berlin med kollektivtrafik?'}
out=[]
for pos,r in enumerate(rows,321):
 src=r['source'].get('other','');before=r['target'].get('other','');after=changes.get(pos,before)
 out.append({'position':pos,'source_id':r['source_id'],'translation_id':r['translation_id'],'source':src,'before':before,'after':after,'decision':'corrected' if after!=before else 'reviewed; retained'})
(p/'assistant-batch-0009-review.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
