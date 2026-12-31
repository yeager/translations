import json,polib,collections,re
from pathlib import Path
p=Path(__file__).parent
root=Path('/tmp/peach-source-review-20261231')
reference=polib.POFile();reference.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
report={}
def flat(d,k=''):
 for a,b in d.items():
  if isinstance(b,dict):yield from flat(b,k+a+'.')
  elif isinstance(b,str):yield k+a,b
for f in sorted((p/'files').glob('*.po')):
 c=f.stem
 base=root/('scripts/locales' if c=='dev' else 'resources/locales')
 en=dict(flat(json.loads((base/'en'/f'{c}.json').read_text())))
 zh=dict(flat(json.loads((base/'zh-CN'/f'{c}.json').read_text())))
 po=polib.pofile(str(f));counts=collections.Counter()
 for e in po:
  if e.obsolete:continue
  counts['entries']+=1
  k=e.msgctxt; base=re.sub(r'_(zero|one|two|few|many|other)$','',k)
  source=zh.get(k,zh.get(base,zh.get(base+'_other'))); english=en.get(k,en.get(base+'_other',en.get(base)))
  if source is None or english is None:counts['missing_source_reference']+=1;continue
  if source!=e.msgid:counts['source_revision_mismatch']+=1;continue
  counts['source_matched']+=1
  if not e.msgstr:counts['empty']+=1
  if e.fuzzy:counts['fuzzy']+=1
  reference.append(polib.POEntry(msgctxt=c+'.'+e.msgctxt,msgid=english,msgstr=e.msgstr))
 report[c]=dict(counts)
reference.save(str(p/'catalog.po'))
(p/'coverage.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report))
