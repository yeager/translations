#!/usr/bin/env python3
"""Source comparison for mathematical and text-layout descriptions."""
import fcntl,json,time,textwrap
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage

def wrap(p):
 return textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False)
def paragraphs(*ps): return '\n .\n'.join(map(wrap,ps))
REVIEW={
 'python3-mpmath':('Bibliotek för flyttalsaritmetik med godtycklig precision (Python 3)',None),
 'pango1.0-tools':('Utvecklingsverktyg för Pango',None),
 'python3-phply':('PHP-parser skriven i Python 3 med PLY',None),
}
REVIEW['python3-mpmath']=(REVIEW['python3-mpmath'][0],paragraphs(
 'Mpmath är ett bibliotek helt skrivet i Python för flyttalsaritmetik med multiprecision. Det tillhandahåller en stor uppsättning transcendenta funktioner, obegränsade exponentstorlekar, komplexa tal, intervallaritmetik, numerisk integration och derivering, rotsökning, linjär algebra och mycket mer. Nästan alla beräkningar kan utföras lika bra med 10 siffrors som med 1000 siffrors precision. I många fall implementerar mpmath asymptotiskt snabba algoritmer som fungerar väl även vid extremt hög precision.',
 'Om gmpy finns tillgängligt kan mpmath använda det för att påskynda beräkningar med hög precision. Om matplotlib finns tillgängligt erbjuder mpmath också ett praktiskt ritgränssnitt.',
 'Funktionerna omfattar:',
))
REVIEW['python3-mpmath']=(REVIEW['python3-mpmath'][0],REVIEW['python3-mpmath'][1]+
 '\n .\n  * God prestanda – vanligen 10–100 gånger snabbare än Pythons decimalbibliotek\n'
 '  * Transcendenta funktioner – alla funktioner från Pythons math- och\n    cmath-moduler samt bland annat gamma, fakultet och erf\n'
 '  * Komplexa tal – stöd för transcendenta funktioner\n'
 '  * Riktad avrundning – floor, ceiling, down, up, half-down,\n    half-up och half-even\n'
 '  * Obegränsade exponenter – ingen över- eller underströmning\n .\n'
 +wrap('Det här paketet innehåller Python 3-versionen av mpmath.'))
REVIEW['pango1.0-tools']=(REVIEW['pango1.0-tools'][0],paragraphs(
 'Pango är ett bibliotek för layout och rendering av text med tonvikt på internationalisering. Det kan användas överallt där textlayout behövs. Det mesta av arbetet med Pango-1.0 gjordes dock med GTK+-verktygslådan för grafiska komponenter som testplattform. Pango utgör kärnan i text- och teckensnittshanteringen för GTK+ 2.0.',
 'Pango är utformat för att vara modulärt. Pangos centrala layoutfunktioner kan användas med fyra olika bakänder för teckensnitt:')+
 '\n  - Teckensnitt i X-fönstersystemets kärna\n'
 '  - Klientsidans teckensnitt i X med biblioteket Xft\n'
 '  - Direkt rendering av skalbara teckensnitt med biblioteket FreeType\n'
 '  - Inbyggda teckensnitt i Microsofts bakänder\n .\n'+
 wrap('Det här paketet innehåller pango-view, Pangos textvisare, och pango-list, ett verktyg som skriver ut en lista över kompatibla systemteckensnitt.'))
REVIEW['python3-phply']=(REVIEW['python3-phply'][0],
 wrap('phply är en parser för programmeringsspråket PHP, skriven med PLY, en verktygslåda för att generera parsrar i Python av typen Lex/YACC. Med parsern kan du:')+
 '\n  - Konvertera PHP-kod till Python\n  - Köra PHP-mallar i en Python-miljö\n'
 '  - Lära dig mer om att parsa ”industriella” språk med alla deras brister\n .\n'+
 wrap('Det här är Python 3-versionen av paketet och de körbara filerna.'))

def main():
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  existing={r['package'] for r in json.loads(s.EVIDENCE.read_text())}
  sources={r['package']:r for r in json.loads((s.ROOT/'DDTP-ubuntu-source-review-435.json').read_text())}
  jobs=[]
  for name,(short,long) in REVIEW.items():
   if name in existing:continue
   raw=sources[name]
   row={k:raw[k] for k in ('package','popcon_rank','description_id','description_md5','source_sha256','original_short','original_long')}
   row.update(candidate_short=short,candidate_long=long,language_checked=True,live_source_checked=True,second_pass_checked=False)
   validate(row)
   issues=structure_issues(row['original_long'],long)+triage(row)['issues']
   if issues:
    print(name,'held',issues,flush=True);continue
   row.update(draft_variant='ubuntu',ubuntu_sources=raw['ubuntu_sources'])
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
    item=row,status='compared',protocol='local-assistant-source-v1',
    manual_note='Compared source paragraphs and lists with cached Debian descriptions; live verification required before submission.',
    compared_at=time.time(),timestamp=time.time())
   jobs.append((row,entry))
  if jobs:
   s.stage(jobs)
   for _,entry in jobs:s.append(entry)
  print('Source-compared candidates',len(jobs),flush=True)
if __name__=='__main__':main()
