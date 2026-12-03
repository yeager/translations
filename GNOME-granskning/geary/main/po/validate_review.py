import re,json,hashlib
from pathlib import Path
import polib
base=Path('/home/yeager/Dokument/ChatGPT/l10n/work-gnome-batch27-20261203/geary/main/po')
original=polib.pofile(str(base/'server-before.po')); reviewed=polib.pofile(str(base/'reviewed.po')); pot=polib.pofile(str(base/'latest.pot'))
fmt=re.compile(r'%(?:\([^)]+\))?[#0 +\-]*(?:\d+|\*)?(?:\.(?:\d+|\*))?[hlL]?[diouxXeEfFgGcrsa%]')
tags=re.compile(r'</?[A-Za-z][^>]*?>')
problems=[]; orig={(e.msgid,e.msgid_plural):e for e in original if not e.obsolete}; potkeys={(e.msgid,e.msgid_plural) for e in pot if not e.obsolete}; active=[e for e in reviewed if not e.obsolete]
for e in active:
 k=(e.msgid,e.msgid_plural)
 if k not in potkeys: problems.append(('pot-key',e.msgid))
 old=orig.get(k)
 if old is None: problems.append(('original-key',e.msgid)); continue
 targets=[e.msgstr] if not e.msgid_plural else [e.msgstr_plural.get(i,'') for i in sorted(e.msgstr_plural)]
 sources=[e.msgid] if not e.msgid_plural else [e.msgid,e.msgid_plural]
 for idx,t in enumerate(targets):
  src=sources[min(idx,len(sources)-1)]
  if sorted(fmt.findall(src))!=sorted(fmt.findall(t)): problems.append(('placeholder',e.msgid,idx,fmt.findall(src),fmt.findall(t)))
  # The example URL is intentionally localized per user instruction; angle metavariable <email> is intentionally localized.
  src_tags=tags.findall(src); tr_tags=tags.findall(t)
  if e.msgid=='Link URL is not correctly formatted, e.g. http://example.com': src_tags=[x for x in src_tags if x!='<example.com>']
  if e.msgid=='From <email>': src_tags=['<e-postadress>']
  if e.msgid!='translator-credits' and src_tags!=tr_tags: problems.append(('markup-or-metavariable',e.msgid,idx,src_tags,tr_tags))
  # Preserve newlines and tabs except the fixed sample date, whose trailing tab remains exact.
  if e.msgid!='translator-credits' and (src.count('\n')!=t.count('\n') or src.count('\t')!=t.count('\t')): problems.append(('linebreak-tab',e.msgid,idx))
 if '_' in e.msgid:
  for target in targets:
   if target.count('_')!=e.msgid.count('_'): problems.append(('accelerator-count',e.msgid,target))
   if re.search(r'_[åäöÅÄÖ]',target): problems.append(('nordic-accelerator',e.msgid,target))
changed=[]
for e in active:
 old=orig.get((e.msgid,e.msgid_plural))
 if old and (e.msgstr!=old.msgstr or e.msgstr_plural!=old.msgstr_plural): changed.append(e)
result={'active':len(active),'translated':sum(e.translated() for e in active),'fuzzy':sum(e.fuzzy for e in active),'untranslated':sum(not e.translated() for e in active),'changed_entries':len(changed),'pot_sha256':hashlib.sha256((base/'latest.pot').read_bytes()).hexdigest(),'problems':problems}
(base/'review-audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result,ensure_ascii=False,indent=2))
if problems: raise SystemExit(1)
