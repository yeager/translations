import gzip,json,glob,collections,bisect,re,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from scan import parse,targets
root=Path(__file__).resolve().parent.parent
seen=set();out=[]
for file in sorted((root/'findings').glob('*.gz')):
 current=None; entries=[]; lines=[]
 for line in gzip.open(file,'rt'):
  r=json.loads(line)
  if 'tool' not in r:current=r;entries=None;continue
  if not r['path'].startswith('trunk6/'):continue
  if r['tool']!='l10n-lint' or r.get('rule') not in ('placeholder-mismatch','escaped-chars-mismatch','url-preservation','protected-markup-content','html-tag-mismatch'):continue
  if entries is None:
   try:entries=[e for e in parse((root/'catalogs'/f"{r['sha256']}.po").read_bytes()) if not e.obsolete and e.msgid]
   except:entries=[]
   lines=[e.linenum for e in entries]
  i=bisect.bisect_right(lines,r['line'])-1
  if i<0:continue
  e=entries[i]
  if e.fuzzy or not e.msgstr:continue
  if not r.get('context','') or (r['context'] not in e.msgid and e.msgid not in r['context']):continue
  key=(e.msgid,e.msgstr)
  if key in seen:continue
  seen.add(key)
  out.append(dict(path=r['path'],sha256=r['sha256'],line=e.linenum,rule=r['rule'],source=e.msgid,target=e.msgstr,context=e.msgctxt or ''))
(root/'priority-candidates.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
print(len(out))
for r in out[:70]:
 print(r['path'],r['line'],r['rule'],repr(r['source'][:140]),'=>',repr(r['target'][:140]))
