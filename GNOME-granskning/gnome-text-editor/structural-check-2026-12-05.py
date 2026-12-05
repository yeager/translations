import json, re, hashlib
from collections import Counter
from pathlib import Path
import polib

root=Path(__file__).parent
items=[
 ('main','po','gnome-text-editor.main.sv.reviewed.po','gnome-text-editor.main.latest-2026-12-05.pot'),
 ('main','help','gnome-text-editor-help.main.sv.reviewed.po','gnome-text-editor-help.main.latest-2026-12-05.pot'),
 ('gnome-51','po','gnome-text-editor.gnome-51.sv.reviewed.po','gnome-text-editor.gnome-51.latest-2026-12-05.pot'),
 ('gnome-51','help','gnome-text-editor-help.gnome-51.sv.reviewed.po','gnome-text-editor-help.gnome-51.latest-2026-12-05.pot'),
]
patterns={
 'format': re.compile(r'%(?:\([^)]+\))?[-+#0 ]*(?:\d+|\*)?(?:\.(?:\d+|\*))?[hlLzjt]*[diouxXeEfFgGcrsa%]'),
 'brace': re.compile(r'\{[^{}]+\}'),
 'url': re.compile(r'https?://[^\s<>"\']+'),
 'code': re.compile(r'`[^`]+`'),
 'tag': re.compile(r'</?[A-Za-z][^>]*?>'),
}
results=[]
for branch,domain,pon,potn in items:
 d=root/branch/domain; po=polib.pofile(str(d/pon)); pot=polib.pofile(str(d/potn))
 def key(e): return e.msgctxt,e.msgid
 pm={key(e):e for e in pot if not e.obsolete}; lm={key(e):e for e in po if not e.obsolete}
 errors=[]; moved=0; reviewed=0
 if set(pm)!=set(lm): errors.append({'kind':'pot-key-mismatch','missing_in_po':len(set(pm)-set(lm)),'extra_in_po':len(set(lm)-set(pm))})
 for k,src in pm.items():
  e=lm.get(k)
  if e is None: continue
  if src.msgid == 'translator-credits':
   # GNOME contributor metadata intentionally contains email addresses and a
   # variable list of credited contributors, so tag/newline parity is N/A.
   reviewed+=1
   continue
  targets=[e.msgstr] if e.msgstr else []
  targets += [e.msgstr_plural[i] for i in sorted(e.msgstr_plural,key=lambda x:int(x)) if e.msgstr_plural[i]]
  if not targets: errors.append({'kind':'empty-target','msgid':src.msgid}); continue
  reviewed+=1
  sources=[src.msgid]
  if src.msgid_plural: sources.append(src.msgid_plural)
  for name,pat in patterns.items():
   source_tokens=Counter(t for s in sources for t in pat.findall(s))
   target_tokens=Counter(t for s in targets for t in pat.findall(s))
   if source_tokens!=target_tokens: errors.append({'kind':f'{name}-token-mismatch','msgid':src.msgid,'source':dict(source_tokens),'target':dict(target_tokens)})
  if src.msgid.count('\n') != sum(t.count('\n') for t in targets): errors.append({'kind':'line-break-count-mismatch','msgid':src.msgid})
  if re.search(r'_(?:å|ä|ö|Å|Ä|Ö)', ''.join(targets)): errors.append({'kind':'non-ascii-accelerator','msgid':src.msgid})
  source_acc=len(re.findall(r'(?<!_)_(?!_)',src.msgid)); target_acc=sum(len(re.findall(r'(?<!_)_(?!_)',t)) for t in targets)
  moved += source_acc != target_acc
 results.append({'branch':branch,'domain':domain,'entries_reviewed':reviewed,'pot_messages':len(pm),'accelerator_count_differences_informational':moved,'errors':errors,'po_sha256':hashlib.sha256((d/pon).read_bytes()).hexdigest(),'pot_sha256':hashlib.sha256((d/potn).read_bytes()).hexdigest()})
(root/'STRUCTURAL-CHECK-2026-12-05.json').write_text(json.dumps({'module':'gnome-text-editor','checked_on':'2026-12-05','rules':'PO/POT keys, placeholders, braces, URLs, inline code, markup tags, line breaks, Swedish accelerator letters', 'documented_exceptions':['translator-credits is contributor metadata; email-like angle brackets and its variable multi-line list are excluded from markup/newline parity.'],'catalogs':results},ensure_ascii=False,indent=2)+'\n')
for x in results: print(x['branch'],x['domain'],f"{x['entries_reviewed']}/{x['pot_messages']}",'accelerator deltas informational',x['accelerator_count_differences_informational'],'errors',len(x['errors']))
