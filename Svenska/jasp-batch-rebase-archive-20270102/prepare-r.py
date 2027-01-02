import pathlib,polib,json
o=pathlib.Path(__file__).parent
tr={}
tr['meta-r']="""Fasta effekter
Slumpmässiga effekter
Ordnade effekter
Skattade
Observerade
Priorfördelning
Övergripande effektstorlek
Fast H
Slumpmässig H
Medelvärdesbildad H
Prior H
Ordnad H
slumpmässig
Det gick inte att rita diagrammet. Bayesfaktorerna innehåller oändlighet.
%1$s och %2$s är effektstorleken på gruppnivå respektive standardavvikelsen.
%s är effektstorleken på gruppnivå.
Bayesfaktor för slumpmässiga effekter H%1$s jämfört med fasta effekter H%1$s.
Posteriorskattningarna bygger på modellerna som antar att en effekt finns. Bayesfaktorn bygger på alla fyra modellerna, med fasta effekter H%2$s och slumpmässiga effekter H%2$s jämfört med fasta effekter H%1$s och slumpmässiga effekter H%1$s.
Modellmedelvärdesbildade posteriorskattningar för %3$s är ännu inte tillgängliga men kommer att läggas till. Bayesfaktorn bygger på alla fyra modellerna, med slumpmässiga effekter H%1$s och H%2$s jämfört med fasta effekter H%1$s och H%2$s.
Bayesfaktor för de (obegränsade/begränsade) slumpmässiga effekterna H%1$s jämfört med de fasta effekterna H%1$s.
Bayesfaktor för fasta effekter H%1$s jämfört med slumpmässiga effekter H%1$s.
De modellmedelvärdesbildade posteriorskattningarna bygger på modellerna som antar att en effekt finns. Bayesfaktorn bygger på alla fyra modellerna, med fasta effekter H%1$s och slumpmässiga effekter H%1$s jämfört med fasta effekter H%2$s och slumpmässiga effekter H%2$s.
Modellmedelvärdesbildade posteriorskattningar för %3$s är ännu inte tillgängliga men kommer att läggas till. Bayesfaktorn bygger på alla fyra modellerna, med fasta effekter H%1$s och H%2$s jämfört med slumpmässiga effekter H%1$s och H%2$s.
Bayesfaktor för fasta effekter H%1$s jämfört med (obegränsade/begränsade) slumpmässiga effekter H%1$s.
Bayesfaktor för ordnade effekter H%1$s jämfört med fasta effekter H%2$s. Bayesfaktorn för modellen med ordnade effekter H%1$s jämfört med modellen med obegränsade (slumpmässiga) effekter H%1$s är %3$.3f.
Bayesfaktor för fasta effekter H%2$s jämfört med ordnade effekter H%1$s. Bayesfaktorn för modellen med obegränsade (slumpmässiga) effekter H%1$s jämfört med modellen med ordnade effekter H%1$s är %3$.3f.
Posteriorfördelning
Fast H%s
Slumpmässig H%s
Ordnad H%s
Posteriorens medelvärde och skattningar av 95%% trovärdighetsintervall från modellen med slumpmässiga effekter.
Posteriorens medelvärde och skattningar av 95%% trovärdighetsintervall från modellen med begränsade slumpmässiga effekter.
Din priorfördelning innehåller negativa värden.
Din priorfördelning innehåller positiva värden.
Den nedre gränsen för 95%% KI måste vara mindre än den övre gränsen.
Du kan inte sätta alla modellers priorsannolikheter till noll.
Det gick inte att anpassa modellen. Kontrollera följande. Har du minst n=2 studier? Om priorfördelningen är trunkerad, stämmer den med data? När de flesta effektstorlekar är negativa kan analysen misslyckas om priorfördelningen begränsas till positiva värden.
Värde
Iteration
Autokorrelation
Kvadrerad Pearsonresidual
Etikett
Vikt
fg
inte tillgängligt
Undergrupp
Varning
F
R²
exponentiell
Ingen
Identitet
Exponentiell
Gaussisk
Linjär
Nivåer
Fast
%1$s mot %2$s
Komponenter
Design
Kvot
Skillnad
Behandling
Rang
Totalt
Metod
Beräknad
Statistisk styrka
Allmänt
Variabel
95%% KI
RMSEA
Modellen måste innehålla minst en prediktor eller ett intercept.
Låg skattningsnoggrannhet. Det minsta effektiva stickprovsantalet (ESS) är %1$.2f < %2$1.0f. Öka antalet iterationer eller justera ”Adapt delta” i avsnittet ”Options” för att förbättra noggrannheten.
Regressionsdiagram
Standardfel
R-hat
Vikter
Median
Diagram för prior- och posteriorfördelningar
Diagnostik
Baslinje
Inklusions-BF
Exklusions-BF
log(Inklusions-BF)
Noll
Modell
AIC-vikt
BIC-vikt
Beta
Logistisk
Varians
%i observation togs bort på grund av saknade värden.
Hamiltonsk Monte Carlo kan vara ogiltig. %i divergent övergång inträffade efter inkörningen. Öka ”Adapt delta” försiktigt tills inga divergenta övergångar återstår.
Den bayesianska andelen saknad information (BFMI) var för låg i %i kedja, vilket tyder på att posteriorfördelningen inte utforskades effektivt. Öka antalet inkörningsiterationer och iterationer.
Hamiltonsk Monte Carlo kan vara ineffektiv. %i övergång överskred maximalt träddjup. Öka ”Maximum tree depth” försiktigt.""".splitlines()
tr['regression-r']="""Prior- och posteriorfördelning
Robusthetskontroll av Bayesfaktorn
Kendalls tau
n
P-värdena motsvarar test av nollhypotesen mot %s.
Resultaten har medelvärdesbildats över nivåerna av %s.
P-värdena har justerats med %s.
Predicerade
Vovk–Sellkes maximala <em>p</em>-kvot. Utifrån <em>p</em>-värdet är de största möjliga oddsen för H%1$s mot H%2$s lika med 1/(-e <em>p</em> log(<em>p</em>)) för <em>p</em> %3$s .37 (Sellke, Bayarri och Berger, 2001).
Variabel
Kontroller av antaganden
Variabler
%1$s%% KI: [%2$s, %3$s]
Det gick inte att rita diagrammet: %s
Vovk–Sellkes maximala <em>p</em>-kvot. Utifrån <em>p</em>-värdet är de största möjliga oddsen för H%1$s mot H%2$s lika med 1/(-e <em>p</em> log(<em>p</em>)) för <em>p</em> %3$s .37 (Sellke, Bayarri och Berger, 2001).
Priorfördelning
Posteriorfördelning
%s%% KI:
användarens priorfördelning
Bredd på den sträckta betapriorn
Modell
Residualernas frihetsgrader
F
fg
Diagnostik
Tolerans
SE
Resultaten är på responsens skala.
Resultaten är inte på responsens skala och kan vara missvisande.
Kvot
fg1
fg2
Autokorrelation
Medelkvadrat
Totalt
Icke-standardiserad
Standardiserad
%.0f%% KI
Bias
Del
Koefficienternas kovariansmatris
Dimension
Minimum
Maximum
Residualer mot predicerade värden
Predicerade värden
Histogram över residualer
Standardiserad %s
Q-Q-diagram över standardiserade residualer
%1$s mot %2$s
Responsoptimerare
Inställningar för responsoptimeraren
Respons
Mål
Målvärde
Vikt
%s-anpassning
Alla
Låg
Hög
Medel
P(exkl)
P(exkl|data)
<em>Varning.</em>
Prestandadiagnostik
Faktor
Förväxlingsmatris
Observerade
Värde
Vissa konfidensintervall kunde inte beräknas.<NEWLINE>Möjligen finns det för få bootstrap-replikat.
Diagnostiska diagram
Kvadrerad Pearsonresidual
Andel sant positiva
Regressionsdiagram""".splitlines()
tr['audit-r']="""Det gick inte att rita diagrammet: %1$s
fg
Värde
Träffsäkerhet
Andel sant positiva
Mått
n
Andel sant positiva
F1-poäng
Observerade
Predicerade
Medelvärde
Frekvens
Procent
slumpmässig
nedre
Standardavvikelse
1
2
Hög
Medel
Låg
Betafördelning
Gammafördelning
Betabinomialfördelning
Binomialfördelning
Poissonfördelning
Hypergeometrisk fördelning
Poster
Totalt
Valda
Median
Varians
Intervall
Minimum
Maximum
ID
Skillnad
Korrigering
Typvärde
Priorfördelning
Posteriorfördelning
Förskjutning""".splitlines()
tr['regression-r']=[x.replace('<NEWLINE>',chr(10)) for x in tr['regression-r']]
for name,component in [('meta-r','jaspmetaanalysis-r'),('regression-r','jaspregression-r'),('audit-r','jaspaudit-r')]:
 p=polib.pofile(str(o/(component+'-live.po')));missing=p.untranslated_entries()
 assert len(missing)==len(tr[name]),(name,len(missing),len(tr[name]))
 f=polib.POFile();f.metadata=p.metadata.copy();changes=[]
 for e,t in zip(missing,tr[name]):
  if e.msgid.startswith('Plotting failed:'):t='Det gick inte att rita diagrammet: Bayesfaktorerna innehåller oändlighet.'
  if 'all four models:' in e.msgid:t=t.replace('alla fyra modellerna, med','alla fyra modellerna: med')
  if e.msgid.startswith('The model could not be fit.'):t=t.replace('Kontrollera följande.','Kontrollera följande:')[:-1]+'?'
  if e.msgid=='Warning:':t='Varning:'
  if e.msgid.startswith('Results are averaged over the levels of:'):t='Resultaten har medelvärdesbildats över nivåerna av: %s.'
  if 'Vovk-Sellke' in e.msgid:
   t=t.replace('kvot. Utifrån','kvot: Utifrån')
   if chr(10) in e.msgid:
    nl=chr(10)
    t=t.replace('-värdet är','-värdet,'+nl+'  är').replace('lika med 1/','lika med'+nl+'  1/').replace(' .37 (Sellke',' .37'+nl+'  (Sellke')
  e.msgstr=t;f.append(polib.POEntry(msgid=e.msgid,msgstr=t,msgctxt=e.msgctxt,flags=e.flags[:]))
  changes.append(dict(context=e.msgctxt,source=e.msgid,target=t))
 p.save(str(o/(name+'-candidate.po')));f.save(str(o/(name+'-focused.po')))
 (o/(name+'-changes.json')).write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
 print(name,len(changes))
