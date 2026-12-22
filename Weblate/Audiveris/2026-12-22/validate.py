import json,re,html
from pathlib import Path
from collections import Counter
D=Path(__file__).parent
src=json.loads((D/'source-entries.json').read_text())['entries']
tr=json.loads((D/'translation-map.json').read_text())
errs=[]
assert len(src)==308 and len(tr)==308
assert len({x['key'] for x in src})==308
for e in src:
 k=e['key']; a=e['value']; b=tr[k]
 if not b: errs.append(f'empty translation: {k}')
 # Java MessageFormat placeholders: keep exact multiset, indexes can reorder but sequence is expected here.
 if Counter(re.findall(r'(?<!\{)\{\d+\}(?!\})',a)) != Counter(re.findall(r'(?<!\{)\{\d+\}(?!\})',b)):
  errs.append(f'placeholder mismatch: {k}: {a!r} => {b!r}')
 if ('<html>' in a) != ('<html>' in b): errs.append(f'HTML wrapper mismatch: {k}')
 if re.findall(r'</?\w+[^>]*>',a) and Counter(re.findall(r'</?\w+[^>]*>',a)) != Counter(re.findall(r'</?\w+[^>]*>',b)):
  errs.append(f'markup mismatch: {k}')
 if re.findall(r'https?://\S+',a) != re.findall(r'https?://\S+',b): errs.append(f'URL mismatch: {k}')
 if a.endswith('  '):
  # source has intentional trailing spaces in one diagnostic; preserve exactly
  if len(a)-len(a.rstrip()) != len(b)-len(b.rstrip()): errs.append(f'trailing whitespace mismatch: {k}')
# Confirm serialization and key set under java.util.Properties-like parser (unicode, backslash escapes, continuations).
def parse(path):
 out={}; logical=''
 for line in path.read_text().splitlines():
  if logical: line=logical+line.lstrip()
  if line.endswith('\\') and not line.endswith('\\\\'):
   logical=line[:-1]; continue
  logical=''
  if not line.strip() or line.lstrip().startswith(('#','!')): continue
  m=re.match(r'((?:\\.|[^:=\s])+)(?:\s*[:=]\s*|\s+)(.*)$',line)
  if not m: errs.append('cannot parse property: '+line); continue
  key=m.group(1).replace('\\ ',' ')
  out[key]=m.group(2)
 if logical: errs.append('dangling continuation')
 return out
serialized=parse(D/'sv-globalmessages.properties')
if set(serialized)!=set(tr): errs.append(f'key coverage mismatch {len(serialized)} vs {len(tr)}')
if errs:
 (D/'validation-errors.txt').write_text('\n'.join(errs)+'\n')
 print('\n'.join(errs)); raise SystemExit(1)
print('PASS: 308 properties keys; nonempty; placeholders, HTML, URLs and preserved trailing spaces match.')
