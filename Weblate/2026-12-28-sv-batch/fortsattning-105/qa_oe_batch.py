import sys,pathlib,subprocess
b=sys.argv[1]
s=pathlib.Path('qa_budget_manual_a.py').read_text().replace('budget-manual-a','oe-batch-'+b)
exec(compile(s,'qa_oe_batch','exec'))
