import json,re,sys
from pathlib import Path
import polib
base=Path('GNOME-granskning/fractal/main/po')
review=json.loads((base/'review-2026-12-07/row-review.json').read_text())
pot=polib.pofile(str(base/'review-2026-12-07/current.pot'))
po=polib.pofile(str(base/'fractal.main.sv.reviewed-2026-12-07.po'))
active_pot=[e for e in pot if not e.obsolete]
active_po=[e for e in po if not e.obsolete]
key=lambda e:(e.msgctxt or '',e.msgid,e.msgid_plural or '')
by_po={key(e):e for e in active_po}
by_pot={key(e):e for e in active_pot}
errors=[]
if len(review)!=len(active_pot): errors.append(f'row count {len(review)} != active POT {len(active_pot)}')
if not all(r.get('reviewed') for r in review): errors.append(f'unreviewed rows: {sum(not r.get("reviewed") for r in review)}')
if set(by_po)!=set(by_pot): errors.append(f'catalog keys differ: POT-only {len(set(by_pot)-set(by_po))}, PO-only {len(set(by_po)-set(by_pot))}')
placeholder=re.compile(r'\{[^{}]+\}|%(?:\([^)]+\))?[#0 +\-]?(?:\d+|\*)?(?:\.(?:\d+|\*))?[hlLzjt]*[diuoxXfFeEgGaAcspn%]')
tags=re.compile(r'</?[A-Za-z][^>]*?>')
accelerator=re.compile(r'_(?!_)(?=[A-Za-z])')
checks=[]
for src in active_pot:
 dst=by_po.get(key(src))
 if dst is None: continue
 targets=[dst.msgstr] if not src.msgid_plural else [dst.msgstr_plural.get(0,''),dst.msgstr_plural.get(1,'')]
 sources=[src.msgid] if not src.msgid_plural else [src.msgid,src.msgid_plural]
 if not src.msgid_plural and not dst.msgstr: errors.append(f'empty translation: {src.msgid!r}')
 if src.msgid_plural and any(not x for x in targets): errors.append(f'empty plural translation: {src.msgid!r}')
 if src.msgid_plural and len(dst.msgstr_plural)<2: errors.append(f'plural forms missing: {src.msgid!r}')
 for n,(s,t) in enumerate(zip(sources,targets)):
  if sorted(placeholder.findall(s))!=sorted(placeholder.findall(t)): errors.append(f'placeholder mismatch row {src.linenum}: {s!r} => {t!r}')
  # gettext's translator-credits is a special marker replaced by the translator credit block.
  if src.msgid != 'translator-credits':
   if tags.findall(s)!=tags.findall(t): errors.append(f'markup mismatch row {src.linenum}: {s!r} => {t!r}')
   if s.count('\n')!=t.count('\n'): errors.append(f'line-break mismatch row {src.linenum}: {s!r} => {t!r}')
  if (len(s)-len(s.lstrip()),len(s)-len(s.rstrip())) != (len(t)-len(t.lstrip()),len(t)-len(t.rstrip())): errors.append(f'boundary whitespace mismatch row {src.linenum}: {s!r} => {t!r}')
  if len(accelerator.findall(s))!=len(accelerator.findall(t)): errors.append(f'accelerator mismatch row {src.linenum}: {s!r} => {t!r}')
  checks.append(1)
# Check active fuzzy/empty entries before compiling.
fuzzy=[e for e in active_po if 'fuzzy' in e.flags]
empty=[e for e in active_po if (not e.msgstr and not any(e.msgstr_plural.values()))]
if fuzzy: errors.append(f'fuzzy active entries: {len(fuzzy)}')
if empty: errors.append(f'untranslated active entries: {len(empty)}')
result={'catalog_rows':len(active_pot),'rows_reviewed':sum(bool(r.get('reviewed')) for r in review),'rows_remaining':sum(not r.get('reviewed') for r in review),'changed_rows':sum(bool(r.get('changed')) for r in review),'active_fuzzy':len(fuzzy),'active_untranslated':len(empty),'format_checks':len(checks),'errors':errors}
(base/'review-2026-12-07/format-validation-full.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result,ensure_ascii=False,indent=2))
if errors: sys.exit(1)
