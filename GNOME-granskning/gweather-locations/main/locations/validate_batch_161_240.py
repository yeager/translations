import json, re, hashlib
from pathlib import Path
import polib
base=Path(__file__).parent
p=polib.pofile(str(base/'gweather-locations.main.sv.reviewed.po'))
entries=[x for x in p if not x.obsolete and (x.msgid or x.msgid_plural)]
assert len(entries)==4927
keys=[(e.msgid,e.msgctxt,e.msgid_plural) for e in entries]
pot=polib.pofile(str(base/'gweather-locations.main.latest-2026-12-04.pot'))
pot_entries=[x for x in pot if not x.obsolete and (x.msgid or x.msgid_plural)]
pot_keys=[(e.msgid,e.msgctxt,e.msgid_plural) for e in pot_entries]
assert keys==pot_keys
bad=[]
placeholder_re=re.compile(r'%(?:\d+\$)?[-+#0 ]*(?:\d+|\*)?(?:\.(?:\d+|\*))?[hlLzjt]*[diuoxXfFeEgGaAcspn%]|\{[^{}]+\}|__[^\s]+?__')
for i in range(160,240):
 s,t=pot_entries[i],entries[i]
 for label,pat in [('placeholders',placeholder_re),('markup',re.compile(r'<[^>]+>')),('hard_breaks',re.compile(r'\n'))]:
  if sorted(pat.findall(s.msgid))!=sorted(pat.findall(t.msgstr)): bad.append({'index':i+1,'key':s.msgid,'kind':label,'source':pat.findall(s.msgid),'target':pat.findall(t.msgstr)})
 if len(re.findall(r'(?<!_)_(?!_)',s.msgid))!=len(re.findall(r'(?<!_)_(?!_)',t.msgstr)): bad.append({'index':i+1,'key':s.msgid,'kind':'accelerators'})
rows=[{'index':i+1,'msgid':entries[i].msgid,'context':entries[i].msgctxt,'msgstr':entries[i].msgstr} for i in range(160,240)]
(base/'hunspell-input-batch-161-240.txt').write_text('\n'.join(x['msgstr'] for x in rows if x['msgstr'])+'\n',encoding='utf-8')
report={'total':4927,'reviewed_rows':240,'remaining_rows':4687,'batch_rows':80,'batch_changed':sum(1 for x in rows if x['msgid'] in {'Norfolk Island','Palestinian Territory','Saint Helena','Saint Kitts and Nevis','Saint Pierre and Miquelon','Saint Vincent and the Grenadines','Sao Tome and Principe','South Georgia and the South Sandwich Islands','Swaziland','Timor-Leste','United Arab Emirates'}),'batch_unchanged':69,'keys_match_pot':keys==pot_keys,'untranslated':sum(not e.msgstr and not e.msgid_plural for e in entries),'fuzzy':sum('fuzzy' in e.flags for e in entries),'placeholder_markup_accelerator_errors':bad,'reviewed_po_sha256':hashlib.sha256((base/'gweather-locations.main.sv.reviewed.po').read_bytes()).hexdigest()}
(base/'structural-validation-batch-161-240.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,ensure_ascii=False))
if bad: raise SystemExit(1)
