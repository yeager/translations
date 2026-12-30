from pathlib import Path
import polib,json
p=Path(__file__).parent
a=polib.pofile(str(p.parent/'fdroid-website-docs-sv-review/website-docs.sv.po'))
replacements={
231:'Därför föredras appar som byggs från källkod i F-Droids huvudförråd. Ibland görs dock undantag av tekniska eller historiska skäl.',
304:'Metadatafilerna är utformade för att vara lätta att läsa och skriva för människor, men de bearbetas och skrivs också av olika skript. Vid behov kan de städas automatiskt, till exempel genom att kommentarer tas bort. Strukturen bevaras, men fälten får en standardiserad ordning. Du kan standardisera alla paket i ett förråd med ett enda kommando utan att ändra innehållets funktion genom att köra:',
663:'Utöver allt detta finns den uppenbara fördelen med en standardiserad och helt reproducerbar byggmiljö. Det går också att anpassa byggmiljöer för enskilda appar.',
798:'F-Droids styrelse är en meritokratisk kommitté som fattar, delegerar och samordnar beslut för användarnas och utvecklarnas gemenskap. Styrelsen kan tillsätta kommittéer eller arbetsgrupper och ge kvalificerade personer roller för rådgivning och stöd. Den hjälper till att fatta beslut när konsensus inte kan nås, vid kontroversiella ändringar, uppdateringar av policyer och fördelning av medel.',
855:'För användare som vill byta från en version signerad av en part till en version signerad av en annan är detta ett *mindre* besvär. En användare som har installerat en version via F-Droid och senare vill byta till en version som du själv signerar och distribuerar på annat håll måste till exempel först avinstallera appen och sedan installera den på nytt. Enbart det är knappast ens ett mindre besvär. Men vid avinstallationen raderas appens privata data, även detta av säkerhetsskäl. Användaren vill därför antagligen exportera dem först och importera dem igen efteråt.',
892:'Ändringar i din app som bryter mot våra [regler för inkludering](../Inclusion_Policy) gör att appen tas bort eller arkiveras. Du kan till exempel välja en licens för framtida versioner som förbjuder andra att distribuera dem eller införa proprietära binärfiler i källkoden. Båda åtgärderna gör att de framtida versionerna inte visas i vårt förråd. För att vi faktiskt ska ta bort hela appen krävs dock betydligt mer, exempelvis allvarliga säkerhetsbrister i tidigare versioner i kombination med opublicerad källkod och en ovilja att samarbeta.',
903:'F-Droid är en appbutik och ansvarar därför helt för att hitta, hämta och installera appar. I praktiken har den alltså redan alla behörigheter. En skadlig appbutik utan behörigheter skulle till exempel kunna ändra varje app vid installationen och på så sätt ge sig själv alla behörigheter via de ändrade apparna. Därför är det så viktigt att en appbutik är fri programvara och granskas offentligt. F-Droid uppfyller båda kraven. F-Droid deklarerar de behörigheter som det faktiskt använder för att vara ärligt och öppet med vad det gör.',
966:'Om du däremot tror att appen följer reglerna för inkludering och ingen diskuterar den på forumet kan du själv bli den första att ta upp den. Se [snabbstartsguiden för inskickning till F-Droid](../Submitting_to_F-Droid_Quick_Start_Guide).',
1866:'Reproducerbara byggen är inget krav för att appar ska finnas på F-Droid. Vi betraktar dem ändå som bästa praxis. Tyvärr är det inte enkelt att gå över till dem senare, eftersom Android inte tillåter uppdateringar med en annan signeringsnyckel. Användarna skulle då behöva installera om appen. Därför rekommenderar vi framför allt reproducerbara byggen för nya appar.',
1909:'De försöker korrigera appen så att eventuell användning av proprietär tredjepartsprogramvara tas bort.'
}
changes=[];delta=polib.POFile();delta.metadata=a.metadata
for i,t in replacements.items():
 e=a[i];before=e.msgstr
 if e.msgid.endswith('\n'):t+='\n'
 if before!=t:
  changes.append(dict(index=i,source=e.msgid,before=before,after=t));e.msgstr=t
  delta.append(polib.POEntry(msgctxt=str(i),msgid=e.msgid,msgstr=t))
a.save(str(p/'website-docs.sv.po'));delta.save(str(p/'review.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(e.msgstr for e in delta)+'\n')
