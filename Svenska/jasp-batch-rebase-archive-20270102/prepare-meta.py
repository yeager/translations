import pathlib,polib,json
o=pathlib.Path(__file__).parent
live=polib.pofile(str(o/'jaspmetaanalysis-qml-live.po'))
sources=list(dict.fromkeys(e.msgid for e in live.untranslated_entries()))
translations="""Statistik
Diagram
Metod
Diagnostik
Diagnostiska diagram
Modell
Positiv
Negativ
Fasta effekter
Slumpmässiga effekter
Priorsannolikhet för modeller
Integration
Observerade
Skattade
Båda
Ordning
Skugga konfidensintervallet på 95 %
Cauchyfördelning
läge:
skalparameter:
Normalfördelning
fg:
Invers gammafördelning
formparameter:
Halv t-fördelning
Rita priorfördelningar
Fallvisa diagnostiska mått
Konfidensintervall
Fördelning
Ingen
nedre
Vikt
Tvåsidig
Klassisk
Bayesiansk
Autokorrelation
Inkörningsperiod
Stickprov
Standardfel
Likformig
Kovariater
Faktorer
Komponenter
Inkludera intercept
Skala
Modelltermer
Term i diagrammet
Horisontell axel
Vertikal axel
Diagramtyp
Histogram
stickprov:
Skattningstabell
Anpassning
Stickprov
Gallra
R-hat
Baslinje
Vikter
Typ
Spår
Täthet för posteriorfördelningens stickprov
Medelvärde över modeller
Villkorlig
Begränsad ML
Struktur
Identitet
Exponentiell
Gaussisk
Linjär
Nivå 1
Nivå 2
Nivå 3
Tid
Euklidisk
Maximum
Annat
MD
SMD
OR
Poster
Medelvärde
SD
R-kvadrat
T-statistika
Alla
Standardfel
Dela
Fast
Brytpunkter
Etikett
Form
Nederst
Till höger
Överst
Till vänster
Maximalt antal iterationer
Iteration
Länk
Skattare
Allmänt
Alfa
Justering av p-värden
Undergrupp
Inkludera hela datamängden i undergruppsanalysen
Inkludera resultaten för hela datamängden i undergruppsanalysen. Alternativet är bara tillgängligt när undergruppsanalysen är vald.
Referenser
R-paket
Standard
Anpassad
Riskskillnad
Storlek
Genomskinlighet
Jitter
Skattning
Trovärdighetsintervall
Diagram för prior- och posteriorfördelningar
Nedre
Övre
Priorfördelning
Behandling
Fullständig
Modellsammanfattning
Storlek på kantetiketter
Standardfel
Exportera
Residualer
Råa
Standardiserade
Titel
Bredd
Test
Siffror
Blå
Procent
Normaliserad
Efter""".splitlines()
assert len(sources)==len(translations),(len(sources),len(translations))
mapping=dict(zip(sources,translations))
focus=polib.POFile();focus.metadata=live.metadata.copy();changes=[]
for e in live:
 if not e.msgstr:
  e.msgstr=mapping[e.msgid]
  if e.msgid=='Sample' and 'MCMC' in (e.msgctxt or ''):e.msgstr='Stickprov'
  focus.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=e.msgstr))
  changes.append(dict(context=e.msgctxt,source=e.msgid,target=e.msgstr))
live.save(str(o/'meta-candidate.po'));focus.save(str(o/'meta-focused.po'))
(o/'meta-changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(o/'meta-text.txt').write_text('\n'.join(e.msgstr for e in focus)+'\n')
for i,s in enumerate(sources):print(i,s,'→',mapping[s])
