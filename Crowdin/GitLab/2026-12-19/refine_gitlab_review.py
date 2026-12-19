import json,re
from pathlib import Path
D=Path(__file__).parent
pfiles=sorted(D.glob('translations-batch-*.json'))
proposals={}
for f in pfiles:proposals.update(json.loads(f.read_text()))
cor=json.loads((D/'namespace-corrections.json').read_text())
fix={
516054:'Kombinera beroendeuppdateringarna i en låsfil till en enda sammanfogningsbegäran.',
516060:'Antal uppdateringar som ingår i en kombinerad sammanfogningsbegäran. Övriga får vänta till nästa körning.',
516588:'Åtgärda den rapporterade koden och kör skanningen av sammanfogningsbegäran igen.',
516838:'Rätta felen innan du checkar in ändringarna till %{branch}. Du kan fortfarande öppna en sammanfogningsbegäran.',
516900:'Dokumentation om diffar för sammanfogningsbegäranden',
517072:'%{boldStart}Icke-AI:%{boldEnd} Ingen sammanfogningsbegäran från GitLab Duo Agent Platform har kopplats till sårbarheten. Detta omfattar manuella korrigeringar och kan även omfatta ändringar i andra sårbarheter.',
517134:'Konflikt i sammanfogningsbegäran',
517138:'Sammanfogningsbegäran markerad som klar',
517530:'Utkast till sammanfogningsbegäran !%{iid}',
517826:'Åtgärden %{action} för händelsen Merge request kan inte användas med Duo Developer.',
517840:'Åtgärden Pipeline failed för händelsen Merge request kan inte användas med det här flödet. Endast Duo Developer stöder åtgärden.',
517920:'Skanningen av affärslogiken slutfördes inte. Kör en ny pipeline för att skanna sammanfogningsbegäran igen.',
518618:'Tid från sammanfogning till driftsättning, i sekunder.',
518638:{'one':'%{count} medlem har markerats','other':'%{count} medlemmar har markerats'},
518640:'%{name} kan inte längre använda Claude i den här gruppen. Hen är fortfarande ansluten och kan använda Claude i andra grupper. Du kan när som helst aktivera åtkomsten igen.',
518656:'Grupper och projekt med nekad åtkomst',
518698:{'one':'Åtkomst har även beviljats för %{count} grupp eller projekt som du inte kan visa.','other':'Åtkomst har även beviljats för %{count} grupper eller projekt som du inte kan visa.'},
518700:'Paketregistertyper vars metadata lagras. Krävs för licensgranskning av CycloneDX-filer och för beroendebrandväggen.',
518706:'Inaktuell',
518710:'Ett paket som aldrig har förekommit i paketmetadatabasen, till exempel ett privat paket. Kontrolleras först. Om paketet saknas i databasen gäller den här raden oavsett vad de andra raderna anger.',
518714:'En version som ännu inte finns i databasen eller som inte kan tolkas som ett versionsnummer.',
518722:'Hjälp vid misslyckad utvärdering',
518730:'Hjälptext för okänd licens',
518734:'Hjälptext för paket som saknas i databasen',
518740:'Hjälptext för version som saknas i databasen',
518872:'Gäller alla undergrupper. Om du senare avmarkerar kryssrutan behåller undergrupperna inställningen. Grupper som redan har lagts till i projekt förlorar åtkomsten medan inställningen är aktiverad och får tillbaka den när den inaktiveras.',
}
# Apply exact corrections to the row-level proposal set.
for sid,val in fix.items():
 if str(sid) in proposals:proposals[str(sid)]=val
# Align established GitLab noun across all changed strings where the prior draft chose a synonym.
def normalize(v):
 if isinstance(v,dict):return {k:re.sub('sammanslagningsbegäran','sammanfogningsbegäran',x,flags=re.I) for k,x in v.items()}
 return re.sub('sammanslagningsbegäran','sammanfogningsbegäran',v,flags=re.I)
for sid,v in list(proposals.items()):proposals[sid]=normalize(v)
# Keep change-only translation data in the three explicit batches.
for f in pfiles:
 d=json.loads(f.read_text())
 for sid in list(d):d[sid]=proposals[sid]
 f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
# Correct high-confidence GitLab terminology in the changed existing strings.
oldfix={
514990:'Jämför licenserna för dina beroenden i den här sammanfogningsbegäran med målgrenen.',
515150:'Stäng arbetsobjektet',
515156:'Skapa sammanfogningsbegäran',
515166:'Markera sammanfogningsbegäran som klar',
515686:'Tjänstekontot för den här automatiseringen får inte ha sammansatt identitet aktiverad.',
515788:'Åtkomst till token för driftsättning och plattformar är blockerad.',
515872:'Token för driftsättning och plattformar',
516054:fix[516054],516060:fix[516060],516588:fix[516588],516838:fix[516838],516900:fix[516900],
517072:fix[517072],517134:fix[517134],517138:fix[517138],517530:fix[517530],517826:fix[517826],517840:fix[517840],517920:fix[517920],
}
for c in cor:
 sid=c['stringId']
 if sid in oldfix and c['pluralCategoryName'] is None:
  c['translation']=oldfix[sid]
 elif c['pluralCategoryName'] is None:
  c['translation']=normalize(c['translation'])
 elif isinstance(c.get('translation'),str):c['translation']=normalize(c['translation'])
# Add deliberate namespace/quality fixes for already-translated changed strings not represented in prior namespace list.
by={c['stringId'] for c in cor}
for sid,text,why in [
 (515150,oldfix[515150],'Used established GitLab term arbetsobjekt for work item.'),
 (515156,oldfix[515156],'Used the established GitLab term sammanfogningsbegäran.'),
 (515166,oldfix[515166],'Used the established GitLab term sammanfogningsbegäran.'),
 (515686,oldfix[515686],'Applied established terminology and corrected an awkward grammatical construction.'),
 (515788,oldfix[515788],'Applied the established GitLab term driftsättning for deployment.'),
 (515872,oldfix[515872],'Applied the established GitLab term driftsättning for deployment.'),
]:
 if sid not in by:
  c=next(x for x in json.loads((D/'gitlab.sv.translations.json').read_text()) if x['stringId']==sid);s=next(x for x in json.loads((D/'gitlab.pot.strings.json').read_text()) if x['id']==sid)
  cor.append({'stringId':sid,'languageId':'sv-SE','pluralCategoryName':None,'translationId':c['translationId'],'source':s['text'],'namespace':None,'before':c['text'],'translation':text,'reason':why})
(D/'namespace-corrections.json').write_text(json.dumps(cor,ensure_ascii=False,indent=2)+'\n')
merged={}
for f in pfiles:merged.update(json.loads(f.read_text()))
(D/'reviewed-proposals.json').write_text(json.dumps(merged,ensure_ascii=False,indent=2)+'\n')
