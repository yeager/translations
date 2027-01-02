import pathlib,polib,json
o=pathlib.Path(__file__).parent
live=polib.pofile(str(o/'jaspsummarystatistics-qml-live.po'))
sources=list(dict.fromkeys(e.msgid for e in live.untranslated_entries()))
translations="""Sammanfattande statistik
Regression
Grupp 1
Lyckade utfall
Stickprovsstorlek
Grupp 2
Deskriptiv statistik
Diagram
Prior- och posteriorfördelning
Sekventiell analys
Priorfördelning
Robusthetskontroll av Bayesfaktorn
Ordning
Jämför med bästa modellen
Avancerade alternativ
Priorsannolikhet för modeller
Stickprovstagning
Antal stickprov
Misslyckade utfall
Alternativhypotes
≠ Testvärde
> Testvärde
< Testvärde
Ytterligare information
Betaprior: parameter a
Betaprior: parameter b
Stickprovsstorlek
Korrelationskoefficient i stickprovet
Pearsons r
Spearmans rho
Korrelerade
Trovärdighetsintervall
Intervall
Bredd på den sträckta betapriorn
R-kvadrat
t
Mått 1 ≠ Mått 2
Mått 1 > Mått 2
Mått 1 < Mått 2
Likelihood
Normalfördelning
Student-t
Binomialfördelning
Medelvärde
t-statistika
SE
Observationer
Fördelning
Parametrar
Trunkering
Spik(x₀)
Normal(μ,σ)
Student-t(μ,σ,v)
Cauchy(x₀,θ)
Beta(α,β)
Likformig(a,b)
nedre
övre
Priorfördelningar
fg
Data
Effektstorlek
N
Konfidensintervall
Priorfördelning
Cohens d
Anpassad
max:
max
Stickprovsstorlek grupp 1
Stickprovsstorlek grupp 2
Medelvärde 1
SD 1
Medelvärde 2
SD 2
Indatatyp
t och stickprovsstorlekar
Cohens d och stickprovsstorlekar
Medelvärden, SD och stickprovsstorlekar
SD
Testvärde
t och stickprovsstorlek
Cohens d och stickprovsstorlek
Medelvärde, SD och stickprovsstorlek
Medelvärdesskillnad
Medelvärdesskillnad, SD och stickprovsstorlek
Klassisk
fg:
Alternativhypotes
Tvåsidig
Större
Mindre""".splitlines()
assert len(sources)==len(translations),(len(sources),len(translations))
mapping=dict(zip(sources,translations));focus=polib.POFile();focus.metadata=live.metadata.copy();changes=[]
for e in live:
 if not e.msgstr:
  e.msgstr=mapping[e.msgid]
  focus.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=e.msgstr))
  changes.append(dict(context=e.msgctxt,source=e.msgid,target=e.msgstr))
live.save(str(o/'summary-candidate.po'));focus.save(str(o/'summary-focused.po'))
(o/'summary-changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(o/'summary-text.txt').write_text('\n'.join(e.msgstr for e in focus)+'\n')
