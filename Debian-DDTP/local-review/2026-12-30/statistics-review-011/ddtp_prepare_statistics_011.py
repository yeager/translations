#!/usr/bin/env python3
import json,textwrap
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_queue_correct_worker import sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
root=Path(__file__).resolve().parent
texts={
'r-cran-ellipse':(
'GNU R-funktioner för att rita ellipser och ellipsliknande konfidensregioner',
['Detta paket innehåller olika rutiner för att rita ellipser och ellipsliknande konfidensregioner, som skapar de diagram som beskrivs i Murdoch och Chow (1996). Det finns också rutiner som skapar profildiagrammen som beskrivs i Bates och Watts (1988), Nonlinear Regression Analysis and its Applications.']),
}
texts['r-cran-spatstat.model']=('Parametrisk statistisk modellering och inferens för familjen spatstat',[
"Familjen spatstat innehåller funktioner för parametrisk statistisk modellering och inferens för rumsliga data, främst rumsliga punktmönster. Analys av rumsliga data på linjära nätverk omfattas av det separata paketet spatstat.linnet. Funktionerna stöder parametrisk modellering, formell statistisk inferens och modellvalidering. Parametriska modeller omfattar Poissonpunktprocesser, Coxpunktprocesser, Neyman-Scott-klusterprocesser, Gibbspunktprocesser och determinantalpunktprocesser. Modeller kan anpassas till data med maximum likelihood, maximal pseudolikelihood, maximal sammansatt likelihood och metoden med minsta kontrast. Anpassade modeller kan simuleras och användas för prediktion. Formell inferens omfattar hypotestester (tester av antal i kvadrater, Cressie-Read-test, Clark-Evans-test, Berman-test, Diggle-Cressie-Loosmore-Ford-test, skanningstest, studentiserat permutationstest, segregationstest, ANOVA-test av anpassade modeller, justerat likelihoodkvottest för sammansatt likelihood, envelopptest, Dao-Genton-test och balanserat oberoende tvåstegstest), konfidensintervall för parametrar och prediktionsintervall för punktantal. Metoder för modellvalidering omfattar hävstång, inflytande, partiella residualer, diagram över tillagda variabler, diagnostiska diagram, pseudoscore-residualdiagram, modellkompensatorer och Q-Q-diagram."
])
rows=[]
for p in json.loads((root/'DDTP-statistics-preflight-011.json').read_text()):
 assert p['owner']=='yeager' and p['source_matches'] and p['previous_matches']
 short,paras=texts[p['package']]
 long='\n .\n'.join(textwrap.fill(t,75,initial_indent=' ',subsequent_indent=' ',break_on_hyphens=False) for t in paras)
 r=dict(package=p['package'],original_short=p['source_short'],original_long=p['source_long'],source_sha256=p['source_sha256'],candidate_short=short,candidate_long=long,translation_sha256=sha(p['live_short'],p['live_long']),language_checked=True,review_stage='yeager_local',review_note='Compared source against Swedish statistical terminology, named tests, model fitting and validation.',advisory_only=True)
 validate(r);assert not structure_issues(r['original_long'],long);assert not issues(r),issues(r)
 rows.append(r)
write_json(root/'DDTP-statistics-owner-correction-011.json',rows)
print('Prepared',len(rows))
