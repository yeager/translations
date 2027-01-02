import pathlib,polib,json,hashlib
o=pathlib.Path(__file__).parent
components=['jaspsurvival-qml','jasprobust-qml','jaspprocess-qml','jaspfactor-qml','jaspreliability-qml']
catalogs={c:polib.pofile(str(o/(c+'-live.po'))) for c in components}
sources=sorted({e.msgid for p in catalogs.values() for e in p.untranslated_entries()})
translations="""     Bootstrap-stickprov
AIC
Lägg till asterisker i tabellen för att ange tre signifikansnivåer.
Lägg till kategoriska variabler som faktorer för att ta med dem i Cox-regressionsmodellen.
Lägg till kontinuerliga variabler som kovariater för att ta med dem i Cox-regressionsmodellen.
Ytterligare utdata
Avancerade alternativ
Slå samman kedjor för täthetsdiagram och histogram
Alla
Analysalternativ
Kontroller av antaganden
Antaganden
Automatisk
Autokorrelation
BIC
Baserat på
Bivariat spridningsdiagram
Bootstrap-stickprov
Nederst
Inkörningsperiod
Om du placerar en oberoende variabel i den här rutan visas olika linjer för den oberoende variabelns olika nivåer.
Om du placerar en oberoende variabel i den här rutan visas olika diagram för den oberoende variabelns olika nivåer.
KI
Fallvisa diagnostiska mått
Ändrar riktningen på differensdiagrammet av typen raincloud så att x-axeln visar den beroende variabeln.
Koefficienternas kovariansmatris
Kolumnnamn
Komponenter
Konfidensintervall
Konfidensintervall
Cooks avstånd >
Korrigering
Räkneprocess
Kovariansmatris
Kovariater
Trovärdighetsintervall
Trovärdighetsintervall
Anpassad
Standard
Beroende variabel
Diagnostik
Visa
Visa felstaplar i diagrammet. Felstaplarna kan visa antingen konfidensintervall eller standardfel.
Visar deskriptiv statistik för residualerna och de predicerade värdena.
Fördelning
Skattare
Uteslut fall med saknade värden listvis
Uteslut fall med saknade värden parvis
Exponentiell
Faktor
Faktorer
Fixera latenta intercept till noll
Fixera manifesta intercept till noll
Fast
Fasta faktorer
Gammafördelning
Gaussisk
Gompertz
Grupperingsvariabel
Heterotrait-monotrait-kvot (HTMT)
Hexagonalt
Histogram
Horisontell axel
Horisontell visning
Identitet
Inkludera
Inkludera hela datamängden i undergruppsanalysen
Inkludera intercept
Inkludera resultaten för hela datamängden i undergruppsanalysen. Alternativet är bara tillgängligt när undergruppsanalysen är vald.
Intervall
JASP
Johnson
Kaplan-Meier
Lavaan-syntax
Till vänster
Linjär
Listvis borttagning
Lokala test
Logaritm
Log-logistisk
Lognormal
MCMC-diagram
Manuell
Maximalt antal iterationer
Medelvärde
Median
Mediatorer
Metod
Mått
Modell
Modellsammanfattning
Index för modererad mediering
Modifieringsindex
Antal stickprov under inkörningsperioden
Antal fördröjningar
Antal stickprov
Nominal
Icke-parametrisk
Ingen
Normalteori
Antal
Antal faktorer
Utelämna residual för enskild indikator
Ordinal
Övriga diagram
Utdataalternativ
Percentil
Diagram
Process
Ger fallvisa diagnostiska mått för residualer och visar fall över ett tröskelvärde baserat på standardiserade residualer (standardvärde: 3) eller Cooks avstånd (standardvärde: 1), eller visar alla fall.
Q-Q-diagram för residualer
Q-Q-diagram för standardiserade residualer
R-kvadrat
R-hat
R-kvadrat
Faktor för upprepade mätningar
Rang
Kvot
Rå
Repeterbarhet
Replikationer
Residualkovarianser
Residualer
Respons
Till höger
Robust tvåstegsmetod
Avrunda steg
SD
Stickprov
Välj den oberoende variabel som ska visas på diagrammets horisontella axel.
Ange slumptalsfrö
Storlek
Standard
Standardfel
Standardfel
Standardiserad
Statistik
Std. residual >
Undergrupp
Tabeller
Test
Anger hur mycket ett fall påverkar regressionsparametrarnas varians. Markeras i tabellen när kovarianskvoten är större än 3 * k/(n-k).
Den beroende variabeln är kontinuerlig.
Skillnaden mellan en parameter skattad med alla fall och med ett fall uteslutet. Markeras i tabellen när absolutvärdet av DFBETAS är större än 1.
Skillnaden mellan det predicerade värdet för ett fall när modellen skattas med respektive utan fallet. Markeras i tabellen när absolutvärdet av DFFITS är större än 3 * sqrt(k/(n-k)).
De oberoende variablerna är kategoriska och den beroende variabeln är kontinuerlig.
Det observerade utfallsvärdets påverkan på de predicerade värdena. Markeras i tabellen när hävstångsvärdet är större än 3 * k/n.
Korrigeringen anses vara konservativ. Risken för typ I-fel minskar, men även den statistiska styrkan minskar.
För att skapa ett deskriptivt diagram väljer du den oberoende variabel som ska placeras på den horisontella axeln. Om det finns flera oberoende variabler kan du visa dem i ett enda diagram genom att placera den andra variabeln i 'Separata linjer', eller i separata diagram genom att placera variabeln i 'Separata diagram'.
Överst
Totalt
Spår
Tvåstegsmetod
Typ
Icke-standardiserad
Variabler
Varians
Varians-kovariansmatris
Wald
Weibull
Viktad
Vikter
medelvärde
skala
form""".splitlines()
assert len(sources)==len(translations),(len(sources),len(translations))
mapping=dict(zip(sources,translations))
for c,p in catalogs.items():
 f=polib.POFile();f.metadata=p.metadata.copy();changes=[]
 for e in p:
  if not e.msgstr:
   e.msgstr=mapping[e.msgid]
   f.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=e.msgstr))
   changes.append(dict(context=e.msgctxt,source=e.msgid,target=e.msgstr))
 name=c.removeprefix('jasp').removesuffix('-qml')
 p.save(str(o/(name+'-candidate.po')));f.save(str(o/(name+'-focused.po')))
 (o/(name+'-changes.json')).write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
 (o/(name+'-text.txt')).write_text('\n'.join(e.msgstr for e in f)+'\n')
 print(name,len(changes))
