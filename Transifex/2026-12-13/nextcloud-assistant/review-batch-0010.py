import json,pathlib
p=pathlib.Path(__file__).parent;rows=json.load(open(p/'unmatched-for-review.json'))[360:400]
changes={363:'Skapa ett bildspel om Nextclouds funktioner',365:'Skriv',366:'Idékläckning',370:'Förslag',377:'Kontextchatten har inte indexerat alla dina dokument än och kan därför sakna underlag för att besvara vissa frågor',380:'Instruktionen får inte vara tom.',386:'Skapa en ny bild',399:'AI-leverantörer måste installeras för att kunna använda assistenten'}
out=[]
for pos,r in enumerate(rows,361):
 src=r['source'].get('other','');before=r['target'].get('other','');after=changes.get(pos,before)
 out.append({'position':pos,'source_id':r['source_id'],'translation_id':r['translation_id'],'source':src,'before':before,'after':after,'decision':'corrected' if after!=before else 'reviewed; retained'})
(p/'assistant-batch-0010-review.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
