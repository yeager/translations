import json, re, hashlib
from collections import Counter
from pathlib import Path
import polib
root=Path(__file__).parent
po_path=root/'gnome-panel.clock.master.sv.reviewed.po'
pot_path=root/'gnome-panel.clock.master.latest-2026-12-04.pot'
po=polib.pofile(str(po_path));pot=polib.pofile(str(pot_path))
active=lambda x:[e for e in x if not e.obsolete]
pa=active(po);ta=active(pot)
keys=lambda es: [(e.msgctxt,e.msgid,e.msgid_plural) for e in es]
assert keys(pa)==keys(ta), 'PO/POT keys differ'
errors=[]
placeholder_re=re.compile(r'%(?:\([^)]+\))?[#0 +\-]?(?:\d+|\*)?(?:\.(?:\d+|\*))?[hlLzjt]*[diouxXeEfFgGcrsa%]')
tag_re=re.compile(r'<[^<>]+>')
for i,(a,b) in enumerate(zip(pa,ta),1):
 if a.msgctxt=='_' and a.msgid=='translator-credits':
  continue
 if a.msgid_plural != b.msgid_plural: errors.append({'row':i,'kind':'plural source mismatch'})
 if a.msgid_plural and len(a.msgstr_plural)!=len(b.msgstr_plural):errors.append({'row':i,'kind':'plural form count mismatch'})
 for n,(src,tgt) in enumerate([(b.msgid,a.msgstr)]+([(b.msgid_plural,a.msgstr_plural.get(0,''))] if b.msgid_plural else [])):
  if Counter(placeholder_re.findall(src))!=Counter(placeholder_re.findall(tgt)):
   errors.append({'row':i,'kind':'placeholder mismatch','source':src,'target':tgt})
  if Counter(tag_re.findall(src))!=Counter(tag_re.findall(tgt)):
   errors.append({'row':i,'kind':'markup mismatch','source_tags':tag_re.findall(src),'target_tags':tag_re.findall(tgt)})
  if src.count('\n')!=tgt.count('\n'):
   # newline differences only matter when source/translation carries embedded hard breaks.
   errors.append({'row':i,'kind':'hard line break count mismatch','source':src.count('\n'),'target':tgt.count('\n')})
blank=[e.msgid for e in pa if not e.msgstr and not e.msgstr_plural]
fuzzy=[e.msgid for e in pa if 'fuzzy' in e.flags]
if blank:errors.append({'kind':'blank translations','count':len(blank)})
if fuzzy:errors.append({'kind':'fuzzy translations','count':len(fuzzy)})
res={'module':'gnome-panel','branch':'master','domain':'clock','checked_on':'2026-12-04','entries':len(pa),'fuzzy':len(fuzzy),'untranslated':len(blank),'source_keys_match_latest_pot':keys(pa)==keys(ta),'structural_errors':errors,'po_sha256':hashlib.sha256(po_path.read_bytes()).hexdigest(),'pot_sha256':hashlib.sha256(pot_path.read_bytes()).hexdigest()}
(root/'structural-validation.json').write_text(json.dumps(res,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(res,ensure_ascii=False,indent=2))
if errors:raise SystemExit(1)
