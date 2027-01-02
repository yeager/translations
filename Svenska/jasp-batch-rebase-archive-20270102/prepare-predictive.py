import pathlib,polib,json,hashlib
o=pathlib.Path(__file__).parent
p=polib.pofile(str(o/'jasppredictiveanalytics-live.po'))
sources=[e.msgid for e in p]
translations="""Kontrollvariabler
Inkludera endast tidigare
Sammanfattning av alla kontrollvariabler
Ordna tabellen efter andel
Transponera tabellen
Diagram över alla kontrollvariabler
Punkter
Linje
Båda
Lägg till jitter
Mått för värden utanför gränserna
Antal
Andel
Andelsgränser för rapportering
Skattningsgräns
Prediktionsgräns
Skattning av andelar
Sammanfatta efter varje
datapunkter
MCMC-dragningar
Multivariat binärt kontrolldiagram
Prediktion
Prediktionshorisont
Prognosdiagram
Prediktionstabell
Visa predikterat antal
Gruppera prediktioner efter intervall om
Beroende variabel
Tidsserievariabel som ska predikteras. (krävs)
Tid
Tidsvariabel där varje värde motsvarar tidsstämpeln för en observation. Följande format kan användas: ['YYYY-MM-DD', 'YYYY/MM/DD', 'YYYY-MM-DD HH:MM:SS', 'YYYY/MM/DD HH:MM:SS'] (krävs)
Kovariater
Kovariater som ska användas i prediktionsmodellen. (valfritt)
Faktorer
Inkludera i träningen
Logisk variabel (endast 0 eller 1) som anger vilka fall som ska användas för att träna och verifiera modellerna (= 1) och vilka fall som ska predikteras (= 0). Variabeln krävs för prediktioner när kovariater och faktorer anges
Deskriptiv statistik för tidsserier
Metod för val av felgränser
σ-tröskel
Trimmat medelvärde
Procent
Anpassad period
Start
Slut
Visa kontrolldiagram
Fördela punkterna jämnt
Punkter
Linje
Båda
Alla data
Kontrollgränser
Visa rutnät
Anpassat diagramfokus
Diagnostik
Tabeller
Anpassat tabellfokus
Diagram
Histogram
Fördröjningar
Partiell autokorrelationsfunktion
Skapande av variabler
Utvärdering av prognoser
Utvärderingsplan
Träningsfönster
Prediktionsfönster
Välj delmängder från:
Maximalt antal delmängder
Kumulativ träning
Visa utvärderingsplan
Modellval
linjär regression – y ~ time
linjär regression – regression
linjär regression – regression + lag
bsts – linjär trendmodell
bsts – linjär trendmodell – regression
bsts – autoregressiv modell
bsts – autoregressiv modell – regression
prophet
prophet – regression
bart – regression
bart – regression + lag
Utvärderingsmått
Probabilistisk
Kontinuerlig rangordnad sannolikhetspoäng
Dawid–Sebastiani-poäng
Logaritmisk poäng
Täckningsgrad
Bias
Sannolikhetsintegraltransform
Deterministisk
Medelabsolutfel
Rotmedelkvadratfel
R²
PIT-täthetsdiagram per intervall
Prediktionsdiagram
Modeller att rita
Bayesiansk modellmedelvärdesbildning för ensembler
Metod
Förväntningsmaximering
Gibbs-stickprovstagning
Nästa testdelmängd
Samma testdelmängd
Sista
% av data
Modellvikter
Visa per delmängd
Framtida prediktion
datapunkter
Alla datapunkter
Hoppa över mellan träningsdelmängder
Imputera saknade värden
Modulen predikterar tidsserier och kombinerar dem med kvalitetskontroll. Därmed går det att förutsäga om en process kommer att överskrida en angiven gräns.
Prediktionstyp
Ingen prognos – endast verifiering
Träningsindikator
Periodisk
Antal perioder
Enhet
Sekunder
Minuter
Timmar
Dagar
Veckor
Månader
År
Prediktiv analys""".splitlines()
assert len(sources)==len(translations),(len(sources),len(translations))
f=polib.POFile();f.metadata=p.metadata.copy();changes=[]
for e,t in zip(p,translations):
 assert not e.msgstr and not e.msgid_plural
 e.msgstr=t;f.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t,flags=e.flags[:]))
 changes.append(dict(context=e.msgctxt,source=e.msgid,target=t))
p.save(str(o/'predictive-candidate.po'));f.save(str(o/'predictive-focused.po'))
(o/'predictive-changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(o/'predictive-text.txt').write_text('\n'.join(e.msgstr for e in f)+'\n')
