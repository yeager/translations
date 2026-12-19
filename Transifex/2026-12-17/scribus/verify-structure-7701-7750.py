import json,re,html
from pathlib import Path
D=json.load(open(Path(__file__).with_name('line-review-7701-7750.json')))
def ph(s): return sorted(re.findall(r'%(?:\d+|[A-Za-z])',s))
def tags(s): return re.findall(r'</?[A-Za-z][^>]*>',s)
issues=[]
for r in D['rows']:
 for form,src in r['source_forms'].items():
  dst=r['after_forms'].get(form,'')
  checks={'placeholders':ph(src)==ph(dst),'html':tags(src)==tags(dst),'newlines':src.count('\n')==dst.count('\n'),'terminal punctuation':(src.rstrip()[-1:] in '.!?…:;' if src.rstrip() else '')==(dst.rstrip()[-1:] in '.!?…:;' if dst.rstrip() else ''),'trailing whitespace':src.endswith(' ')==dst.endswith(' ')}
  for name,ok in checks.items():
   if not ok:issues.append((r['row'],name,src,dst))
 if r['row']==7192:
  # The mnemonic is deliberately moved from the initial ampersand to a Swedish letter.
  pass
print('rows',len(D['rows']))
for x in issues: print('ISSUE',repr(x))
if issues: raise SystemExit(1)
print('placeholders, markup, newline count, terminal punctuation, trailing spaces: all match')
