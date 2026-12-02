import json,re,sys
from pathlib import Path
import polib
D=Path(__file__).parent
p=polib.pofile(str(D/'gimp-help.master.menus-colors.sv.reviewed-2026-12-03.po'))
pot=polib.pofile(str(D/'latest-2026-12-03.pot'))
orig=polib.pofile(str(D/'gimp-help.master.menus-colors.sv.original-2026-12-03.po'))
active=lambda po:{e.msgid:e for e in po if not e.obsolete}
pa,ta,oa=active(p),active(pot),active(orig)
assert set(pa)==set(ta)==set(oa), (len(pa),len(ta),len(oa))
markup=re.compile(r'<\/?[A-Za-z][^>]*?>')
placeholders=re.compile(r'%(?:\d+\$)?[+-]?(?:\d+|\*)?(?:\.\d+)?[diouxXeEfFgGcrsa%]|\{[A-Za-z_][\w.-]*\}|__[A-Za-z][A-Za-z0-9_]*__')
rows=[]; errs=[]
for key,e in pa.items():
 src=ta[key]
 if not e.msgstr and not e.msgstr_plural: errs.append({'key':key,'issue':'empty'})
 if e.fuzzy: errs.append({'key':key,'issue':'fuzzy'})
 sm=markup.findall(src.msgid); tm=markup.findall(e.msgstr)
 # Compare XML tag names and attributes exactly; text content is naturally localized.
 norm=lambda tags:[re.sub(r'\s+',' ',x) for x in tags]
 if norm(sm)!=norm(tm): errs.append({'key':key,'issue':'markup','source':sm,'target':tm})
 sp=sorted(placeholders.findall(src.msgid)); tp=sorted(placeholders.findall(e.msgstr))
 if sp!=tp: errs.append({'key':key,'issue':'placeholder','source':sp,'target':tp})
 sn=re.findall(r'\d+',src.msgid); tn=re.findall(r'\d+',e.msgstr)
 if sn!=tn: errs.append({'key':key,'issue':'numeric-values','source':sn,'target':tn})
 if e.msgid.startswith('@@image:'): continue
 tr=e.msgstr or '\n'.join(e.msgstr_plural.values())
 txt=markup.sub(' ',tr)
 txt=re.sub(r'&(?:amp|lt|gt|quot|apos|#\d+|#x[0-9A-Fa-f]+);',' ',txt)
 txt=re.sub(r'<[^>]+>',' ',txt)
 txt=re.sub(r'\s+',' ',txt).strip()
 if txt: rows.append(txt)
orig_fuzzy=sum('fuzzy' in e.flags for e in oa.values())
orig_trans=sum(bool(e.msgstr or e.msgstr_plural) and 'fuzzy' not in e.flags for e in oa.values())
orig_empty=sum(not e.msgstr and not e.msgstr_plural for e in oa.values())
new=sum(not bool(oa[k].msgstr or oa[k].msgstr_plural) and bool(e.msgstr or e.msgstr_plural) for k,e in pa.items())
changed=sum((oa[k].msgstr or dict(oa[k].msgstr_plural))!=(e.msgstr or dict(e.msgstr_plural)) and bool(oa[k].msgstr or oa[k].msgstr_plural) for k,e in pa.items())
metadata=sum(k.startswith('@@image:') for k in pa)
visible=len(pa)-metadata
report={'active_entries':len(pa),'source_entries':len(ta),'translated':sum(bool(e.msgstr or e.msgstr_plural) for e in pa.values()),'fuzzy':sum('fuzzy' in e.flags for e in pa.values()),'untranslated':sum(not e.msgstr and not e.msgstr_plural for e in pa.values()),'visible_entries':visible,'image_metadata_entries':metadata,'before':{'translated':orig_trans,'fuzzy':orig_fuzzy,'untranslated':orig_empty},'new_translations':new,'changed_existing_nonfuzzy':sum('fuzzy' not in oa[k].flags and bool(oa[k].msgstr) and oa[k].msgstr!=pa[k].msgstr for k in pa),'fuzzy_entries_reviewed':sum('fuzzy' in oa[k].flags for k in pa),'visible_before':{'translated':sum(not e.msgid.startswith('@@image:') and bool(e.msgstr) and 'fuzzy' not in e.flags for e in oa.values()),'fuzzy':sum(not e.msgid.startswith('@@image:') and 'fuzzy' in e.flags for e in oa.values()),'untranslated':sum(not e.msgid.startswith('@@image:') and not e.msgstr for e in oa.values())},'metadata_before':{'translated':sum(e.msgid.startswith('@@image:') and bool(e.msgstr) and 'fuzzy' not in e.flags for e in oa.values()),'fuzzy':sum(e.msgid.startswith('@@image:') and 'fuzzy' in e.flags for e in oa.values()),'untranslated':sum(e.msgid.startswith('@@image:') and not e.msgstr for e in oa.values())},'markup_placeholder_errors':errs,'hunspell_text_lines':len(rows)}
(D/'custom-validation-2026-12-03.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
(D/'hunspell-input-2026-12-03.txt').write_text('\n'.join(rows)+'\n')
print(json.dumps(report,ensure_ascii=False,indent=2))
if errs: sys.exit(1)
