from pathlib import Path
import json
p=Path(__file__).parent
t=json.loads((p.parent/'nelson-source-coverage-20270101/translations.json').read_text())
f={}
for k,v in t.items():
 if k.startswith('Converged to an infeasible point.') and 'satisfied' in k:
  f[k]='Konvergerade till en otillåten punkt.\n\nfmincon stannade eftersom det aktuella steget är mindre än\nsteglängdstoleransen, men bivillkoren inte är uppfyllda inom\nbivillkorstoleransen.'
 if k.startswith('Equation solved: The sum of squared function values'):
  f[k]='Ekvationen löstes. Kvadratsumman av funktionsvärdena, r = %e,\när mindre än options.FunctionTolerance = %e.'
 if k.startswith('Local minimum possible.') and ('the magnitude of the search direction' in k or 'the size of the current step is less than' in k) and 'the value of the step size tolerance.' in k:
  name='%s'
  if 'fmincon' in k:continue
  desc='sökriktningens storlek' if 'search direction' in k else 'det aktuella stegets storlek'
  f[k]='Lokalt minimum är möjligt.\n\n'+name+' stannade eftersom '+desc+' är mindre än\nsteglängdstoleransen.'
 if k.startswith('Local minimum possible.') and 'fmincon stopped' in k and 'satisfied' in k:
  f[k]='Lokalt minimum är möjligt.\n\nfmincon stannade eftersom det aktuella steget är mindre än\nsteglängdstoleransen och bivillkoren är uppfyllda inom\nbivillkorstoleransen.'
 if k=='EXPECTED must match the number of bins.':f[k]='EXPECTED måste motsvara antalet intervall.'
 if k.startswith('Problem appears unbounded.') and 'objective function limit' in k:
  f[k]='Problemet verkar vara obegränsat.\n\nfmincon stannade eftersom målfunktionens värde är mindre än\ngränsvärdet för målfunktionen.'
(p/'fixes.json').write_text(json.dumps(f,ensure_ascii=False,indent=2))
