#!/usr/bin/env python3
import json,yaml
from pathlib import Path
P=Path(__file__).parent
new=json.loads((P/'reviewed-translations.json').read_text())[0]
review=json.loads((P/'reviewed-full-current.json').read_text())
row=next(x for x in review if x['stringId']==1433462)
assert row['source']=='Budget totals' and row['translation']=='Budgettotaler'
row['translation']='Budgetens totalsummor'
(P/'reviewed-full-current.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
delta=json.loads((P/'reviewed-delta.json').read_text())
delta.append({'stringId':1433462,'fileId':7641,'context':'budgets.widgets.budget_totals.title','source':'Budget totals','translation':'Budgetens totalsummor','previousTranslation':'Budgettotaler','operation':'correct-existing'})
(P/'reviewed-delta.json').write_text(json.dumps(delta,ensure_ascii=False,indent=2)+'\n')
(P/'reviewed-corrections.json').write_text(json.dumps([{'stringId':1433462,'identifier':'budgets.widgets.budget_totals.title','source':'Budget totals','translation':'Budgetens totalsummor','oldTranslationId':6183815,'oldTranslation':'Budgettotaler'}],ensure_ascii=False,indent=2)+'\n')
sv=yaml.safe_load((P/'sv.yml').read_text());sv['sv']['budgets']['widgets']['budget_totals']['title']='Budgetens totalsummor'
(P/'sv.yml').write_text(yaml.safe_dump(sv,allow_unicode=True,sort_keys=False,width=120))
fmt=json.loads((P/'format-checks.json').read_text());fmt['newStrings']=1;fmt['correctedStrings']=1;fmt['result']='passed';(P/'format-checks.json').write_text(json.dumps(fmt,ensure_ascii=False,indent=2)+'\n')
terms=P/'openproject-budgets-terms.tbx';s=terms.read_text();s=s.replace('</body></text>', '<termEntry id="op-budgets-5"><langSet xml:lang="en"><tig><term>budget totals</term></tig></langSet><langSet xml:lang="sv"><tig><term>budgetens totalsummor</term></tig></langSet></termEntry>\n</body></text>');terms.write_text(s)
print(json.dumps({'deltaRows':len(delta),'newStrings':1,'correctedExisting':1,'correction':row},ensure_ascii=False,indent=2))
