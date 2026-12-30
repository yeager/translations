from pathlib import Path
import polib,json,collections,subprocess
root=Path(__file__).resolve().parent
counts=collections.Counter(); by=[]; shared=collections.defaultdict(list); texts=[]
for p in sorted((root/'catalogs').glob('*.po')):
 po=polib.pofile(str(p)); c=collections.Counter()
 for e in po:
  if e.obsolete:c['obsolete']+=1;continue
  c['active']+=1
  if e.fuzzy:c['fuzzy']+=1
  if not e.msgstr and not any(e.msgstr_plural.values()):c['untranslated']+=1;continue
  if e.fuzzy:continue
  c['translated']+=1
  if e.msgid_plural:c['plural']+=1
  for t in ([e.msgstr] if not e.msgid_plural else list(e.msgstr_plural.values())):
   if t:texts.append(t)
  if not e.msgctxt and not e.msgid_plural:shared[e.msgid].append((p.stem,e.msgstr))
 by.append(dict(component=p.stem,**c));counts.update(c)
diff=[dict(source=s,variants=v) for s,v in shared.items() if len(v)>1 and len(set(t for _,t in v))>1]
(root/'inventory.json').write_text(json.dumps(dict(totals=counts,components=by,shared_differences=len(diff)),ensure_ascii=False,indent=2)+'\n')
(root/'shared-differences.json').write_text(json.dumps(diff,ensure_ascii=False,indent=2)+'\n')
(root/'text.txt').write_text('\n'.join(texts)+'\n')
print(dict(counts),'shared differences',len(diff))
