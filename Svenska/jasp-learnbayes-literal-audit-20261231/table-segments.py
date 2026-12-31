from pathlib import Path
import json
r=Path(__file__).resolve().parent
a=json.loads((r/'segments.json').read_text())
pairs={
"It is composed of the following columns:":"Den består av följande kolumner:",
"The table is composed of the following columns:":"Tabellen består av följande kolumner:",
"'Hypothesis' - the specified hypothesis names":"”Hypotes” – de angivna hypotesnamnen",
"'P(H)' - the prior probability of the hypothesis":"”P(H)” – hypotesens priora sannolikhet",
"'log(likelihood)' - the log of the marginal likelihood of the hypothesis":"”log(likelihood)” – logaritmen av hypotesens marginella likelihood",
"'P(H|data)' - the posterior probability of the hypothesis (after updating with the data)":"”P(H|data)” – hypotesens posteriora sannolikhet efter uppdatering med data",
"'Inclusion BF' - the inclusion Bayes factor for the hypothesis (change from prior to posterior odds for including the hypothesis)":"”Inklusions-BF” – hypotesens inklusions-Bayesfaktor, förändringen från priorodds till posteriorodds för att inkludera hypotesen",
"'BF' - the Bayes factor comparing the predictive performance of the current hypothesis to the best performing hypothesis":"”BF” – Bayesfaktorn som jämför den aktuella hypotesens prediktiva förmåga med den bäst presterande hypotesens",
"'BF' - the Bayes factor comparing the predictive performance of the current hypothesis to the hypothesis selected in the 'vs.' dropdown menu":"”BF” – Bayesfaktorn som jämför den aktuella hypotesens prediktiva förmåga med hypotesen som valts i rullgardinsmenyn ”mot”",
"'Model' - the specified model names":"”Modell” – de angivna modellnamnen",
"'Posterior (%1$s)' - the estimated posterior distribution for parameter %1$s (used for prediction)":"”Posterior (%1$s)” – den skattade posteriorfördelningen för parametern %1$s (används för prediktion)",
"'P(H|data)' - the posterior probability of the hypothesis (after updating with the data)":"”P(H|data)” – hypotesens posteriora sannolikhet efter uppdatering med data",
"'Prediction (Successes)' - the predictive distribution for new data":"”Prediktion (framgångar)” – prediktionsfördelningen för nya data",
"'Prediction' - the predictive distribution for new data":"”Prediktion” – prediktionsfördelningen för nya data",
}
for en,sv in [('Mean','medelvärde'),('Median','median'),('Mode','typvärde')]:
 pairs[f"'Posterior {en}' - the {en.lower()} of the specified posterior distribution"]=f"”Posterior {sv}” – posteriorfördelningens {sv}"
 pairs[f"'Prediction {en}' - the {en.lower()} of predicted data"]=f"”Prediktionens {sv}” – predicerade datas {sv}"
out={}
for i in [111,112,113,*range(139,151)]:
 s=a[i]['source']
 for en,sv in sorted(pairs.items(),key=lambda x:-len(x[0])):s=s.replace(en,sv)
 assert "the specified" not in s and " - " not in s,(i,s)
 out[str(i)]=s
(r/'table-segments.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
