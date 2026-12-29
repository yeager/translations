"""Check the upstream English Fluent catalogs since the reviewed revision."""
from pathlib import Path
import subprocess,json
root=Path(__file__).resolve().parent
repo=Path('/tmp/luft-source')
base='8f8003c74176ba182f045b71d187eccc0b66a580'
def git(*args):
 return subprocess.check_output(['git','-C',str(repo),*args],text=True)
head=git('rev-parse','origin/main').strip()
paths=git('diff','--name-status',base,head,'--','*/locales/en/*.ftl').splitlines()
bot='507b603cb67df48d25c8d6cab3cba3d84d3833df'
botpaths=git('diff','--name-status',bot,head,'--','*/locales/en/*.ftl').splitlines()
docs=git('diff','--name-status',base,head,'--','web/docs/src/content/docs').splitlines()
out={'reviewed_revision':base,'upstream_main':head,'babblebird_base':bot,
     'english_changes_since_review':paths,'english_changes_vs_babblebird':botpaths,
     'documentation_changes_since_review':docs,
     'note':'Fluent catalog coverage excludes Markdown documentation. Changed documentation may need a separate translation workflow.'}
(root/'qa/source-drift.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
