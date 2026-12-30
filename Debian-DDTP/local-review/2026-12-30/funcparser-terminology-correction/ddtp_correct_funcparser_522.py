"""Correct terminology in the locally reviewed funcparserlib candidate."""
import fcntl,json,time
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_package_flags import flag
from ddtp_queue_correct_worker import candidate_sha
from ddtp_source_comparisons_446 import wrap
from ddtp_source_comparisons_522 import REVIEW
root=Path(__file__).resolve().parent
with (root/'.ddtp-workbench-stage.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 evidence=next(r for r in json.loads(s.EVIDENCE.read_text()) if r['package']=='python3-funcparserlib')
 old=next(r for r in json.loads((root/evidence['batch']).read_text()) if r['package']=='python3-funcparserlib')
 assert candidate_sha(old)==evidence['candidate_sha256']
 row=dict(old)
 row['candidate_short']='Bibliotek för rekursiv nedstigningsanalys för Python 3'
 row['candidate_long']='\n .\n'.join(map(wrap,[
  'För Python 3. Parserkombinatorer är helt enkelt funktioner av högre ordning som tar syntaxanalysatorer som argument och returnerar dem som resultat. Parserkombinatorer är:',
  'Förstklassiga värden. Mycket lätta att kombinera. Tenderar att göra koden kompakt. Liknar den läsbara notationen för xBNF-grammatiker.',
  'Syntaxanalysatorer som skapats med funcparserlib är syntaxanalysatorer av typen LL(*) helt i Python. Det innebär att de är mycket enkla att skriva utan att behöva tänka på framåtblickande och avancerad syntaxanalys. Rekursiv nedstigningsanalys är dock en ganska långsam metod jämfört med LL(k)- eller LR(k)-algoritmer.',
  'Det främsta användningsområdet för funcparserlib är därför att analysera små språk eller externa DSL:er (domänspecifika språk).',
  'Själva biblioteket är mycket litet. Källkoden omfattar bara 0,5 KLOC med många kommentarer. Det har felrapportering för det längsta analyserade prefixet samt en liten lexergenerator för att spåra tokenpositioner.'
 ]))
 assert candidate_sha(row)!=candidate_sha(old)
 flag(old['package'],'manual_hold','Incorrect Swedish terminology for recursive descent parsing',old['source_sha256'],candidate_sha(old))
 row['review_note']='Corrected recursive descent terminology; source compared locally.'
 s.stage([(row,dict(manual_note=row['review_note'],compared_at=time.time()))])
