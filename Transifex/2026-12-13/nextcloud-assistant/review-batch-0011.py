import json,pathlib
p=pathlib.Path(__file__).parent;rows=json.load(open(p/'unmatched-for-review.json'))[400:440]
changes={401:'Assistentens alternativ har sparats',402:'Det gick inte att spara assistentens alternativ',403:'Spela automatiskt upp ljudsvar i chatten',409:'Konfigurerade serverdelar',410:'Följande tjänster används som serverdelar för Nextcloud Assistant:',412:'Plats där assistenten lagrar innehåll som den skapar åt dig. Lämna fältet tomt om du vill använda namnet som administratören har angett. Om du ändrar namnet flyttas inte befintliga filer.',414:'Sparade samtal',415:'Följande samtal har sparats i minnet av assistentchatten och används i varje ny konversation:',419:'Du kan stänga assistenten eller titta på andra uppgifter utan risk',420:'Det tar längre tid än väntat att starta uppgiften. Kontakta administratören för att kontrollera att assistenten är rätt konfigurerad.',434:'Kassera inspelningen',438:'Länken för att dela utdatafilen har kopierats till urklipp'}
out=[]
for pos,r in enumerate(rows,401):
 src=r['source'].get('other','');before=r['target'].get('other','');after=changes.get(pos,before)
 out.append({'position':pos,'source_id':r['source_id'],'translation_id':r['translation_id'],'source':src,'before':before,'after':after,'decision':'corrected' if after!=before else 'reviewed; retained'})
(p/'assistant-batch-0011-review.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
