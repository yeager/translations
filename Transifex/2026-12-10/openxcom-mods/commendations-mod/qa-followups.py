import json
from pathlib import Path
D=Path(__file__).parent
p=D/'review-proposal.json';rows=json.load(open(p))
fix={54:'Flankeringsmedaljen',75:'Medaljen för lyckoträffar',76:'Ges till en soldat som har trotsat oddsen och träffat ett avsett mål med ett osannolikt skott',127:'Ges till en soldat som dödar en robotfiende med en sprängladdning',140:'{NEWLINE}”Mitt riktmedel stadigt, {NEWLINE} avtryckaren kall,{NEWLINE} jag känner rekylen{NEWLINE} och ser honom falla.{NEWLINE}Uppdraget utfört, {NEWLINE} jag tar min utrustning.{NEWLINE}Jag rengör geväret{NEWLINE} bakom fronten.”{NEWLINE} – Marinsoldatskytt{NEWLINE} {NEWLINE} Utmärkelsen uppmärksammar skicklighet i att fälla fiender på långt håll. {NEWLINE} {NEWLINE} Den delas ut för var tredje träff på långt håll och har fyra nivåer.',158:'”Jag ger aldrig upp. Mitt land förväntar sig att jag är fysiskt hårdare och mentalt starkare än mina fiender. Om jag slås ned reser jag mig igen – varje gång. Jag använder varje uns av min kvarvarande styrka: för att skydda mina kamrater och slutföra vårt uppdrag. Jag är aldrig ute ur striden.”{NEWLINE} – Marcus Luttrell {NEWLINE} {NEWLINE} När gruppen håller på att utplånas håller denna soldat huvudet kallt och lyckas rädda landningsfarkosten. {NEWLINE} {NEWLINE} Den ensamma överlevande från ett uppdrag får medaljen endast en gång.',161:'”Beständighet, uthållighet och ihärdighet trots alla hinder, motgångar och omöjligheter: det är detta som skiljer den starka själen från den svaga.”{NEWLINE} – Thomas Carlyle{NEWLINE} {NEWLINE} Utmärkelsen ges till soldater som har deltagit i många uppdrag. Deras pålitlighet och uthållighet har gjort dem till betrodda veteraner i styrkan. {NEWLINE} {NEWLINE} Den delas ut vid 4, 8, 12, 16, 20, 25, 30, 35, 40 och 50 uppdrag.',41:'”Det är ingenting att dö. Det fruktansvärda är att inte leva.” {NEWLINE} – Victor Hugo, Les Misérables{NEWLINE} {NEWLINE} När hjältar dör lever deras gärningar vidare. XCOM-soldaternas bedrifter glöms inte när de stupar i ärorik strid. {NEWLINE} {NEWLINE} Orden tilldelas den soldat som har högst poäng bland de stupade. Utmärkelsen ges till nytillkomna i de fallnas led eftersom de hade högst poäng vid dödstillfället. Flera soldater kan få denna postuma hedersbetygelse.',51:'Orden för de stupade',93:'Orden till de saknade',94:'Ges till minne av en saknad soldat och för att hedra hens insats för jordens försvar.'}
changes=[]
for i,v in fix.items():
 old=rows[i]['target']['other']
 if old!=v:
  changes.append({'appearance_order':i,'key':rows[i]['key'],'old_target':old,'new_target':v})
  rows[i]['target']={'other':v}
p.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(D/'qa-followups.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print('follow-up edits',len(changes))
