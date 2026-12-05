import hashlib,json,re
from pathlib import Path
import polib
base=Path(__file__).parent
po=polib.pofile(str(base/'gweather-locations.main.sv.reviewed.po'))
pot=polib.pofile(str(base/'gweather-locations.main.latest-2026-12-05.pot'))
entries=[x for x in po if not x.obsolete and (x.msgid or x.msgid_plural)]
sources=[x for x in pot if not x.obsolete and (x.msgid or x.msgid_plural)]
original=[x for x in polib.pofile(str(base/'gweather-locations.main.sv.original.po')) if not x.obsolete and (x.msgid or x.msgid_plural)]
assert len(entries)==len(sources)==len(original)==4927
keys=[(e.msgid,e.msgctxt,e.msgid_plural) for e in entries]
pot_keys=[(e.msgid,e.msgctxt,e.msgid_plural) for e in sources]
assert keys==pot_keys
placeholder_re=re.compile(r'%(?:\d+\$)?[-+#0 ]*(?:\d+|\*)?(?:\.(?:\d+|\*))?[hlLzjt]*[diuoxXfFeEgGaAcspn%]|\{[^{}]+\}|__[\w]+__')
checks=[]; errors=[]
for i in range(1040,1120):
 s,t,o=sources[i],entries[i],original[i]
 for kind,pat in [('placeholders',placeholder_re),('markup',re.compile(r'<[^>]+>')),('hard_breaks',re.compile(r'\n'))]:
  if sorted(pat.findall(s.msgid))!=sorted(pat.findall(t.msgstr)): errors.append({'index':i+1,'msgid':s.msgid,'kind':kind})
 if len(re.findall(r'(?<!_)_(?!_)',s.msgid))!=len(re.findall(r'(?<!_)_(?!_)',t.msgstr)): errors.append({'index':i+1,'msgid':s.msgid,'kind':'accelerators'})
 if t.msgstr!=o.msgstr: checks.append({'index':i+1,'source':s.msgid,'old':o.msgstr,'new':t.msgstr})
rows=[entries[i].msgstr for i in range(1040,1120) if entries[i].msgstr]
(base/'hunspell-input-batch-1041-1120.txt').write_text('\n'.join(rows)+'\n',encoding='utf-8')
report={'total':4927,'reviewed_rows':1120,'remaining_rows':3807,'batch_rows':80,'batch_changed':len(checks),'batch_changes':checks,'batch_new_translations':sum(original[i-1].msgstr==original[i-1].msgid and entries[i-1].msgstr!=original[i-1].msgstr for i in range(1041,1121)),'batch_corrected_existing':sum(original[i-1].msgstr!=original[i-1].msgid and entries[i-1].msgstr!=original[i-1].msgstr for i in range(1041,1121)),'batch_unchanged':80-len(checks),'keys_match_pot':keys==pot_keys,'untranslated':sum(not e.msgstr and not e.msgid_plural for e in entries),'fuzzy':sum('fuzzy' in e.flags for e in entries),'placeholder_markup_accelerator_errors':errors,'reviewed_po_sha256':hashlib.sha256((base/'gweather-locations.main.sv.reviewed.po').read_bytes()).hexdigest()}
(base/'structural-validation-batch-1041-1120.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,ensure_ascii=False))
if errors: raise SystemExit(1)
