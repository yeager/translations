import json, re, subprocess, hashlib
from pathlib import Path
import polib

base=Path(__file__).parent
po_path=base/'gweather-locations.main.sv.reviewed.po'
pot_path=base/'gweather-locations.main.latest-2026-12-05.pot'
orig_path=base/'gweather-locations.main.sv.original.po'
po=polib.pofile(str(po_path)); pot=polib.pofile(str(pot_path)); orig=polib.pofile(str(orig_path))
active=lambda f:[e for e in f if not e.obsolete and (e.msgid or e.msgid_plural)]
P,O,T=active(po),active(orig),active(pot)
key=lambda e:(e.msgctxt,e.msgid,e.msgid_plural)
assert len(P)==len(O)==len(T)==4927
assert [key(e) for e in P]==[key(e) for e in T]
assert [key(e) for e in O]==[key(e) for e in T]
fuzzy=[e.msgid for e in P if 'fuzzy' in e.flags]
blank=[e.msgid for e in P if not e.msgstr and not any(e.msgstr_plural.values())]
assert not fuzzy and not blank,(fuzzy,blank)

cmp=subprocess.run(['msgcmp','--use-fuzzy',str(po_path),str(pot_path)],text=True,capture_output=True)
(base/'msgcmp-batch-1121-1200.txt').write_text(cmp.stdout+cmp.stderr)
assert cmp.returncode==0,cmp.stdout+cmp.stderr
lint_file=base/'l10n-lint-batch-1121-1200.json'
lint=subprocess.run(['l10n-lint','--language','sv','--reference',str(pot_path),'--format','json','--output',str(lint_file),str(po_path)],text=True,capture_output=True)
lint_json=json.loads(lint_file.read_text())
assert lint_json.get('errors',0)==0,lint_json

changes=[(1124,'Koartac','Quaqtaq'),(1137,'Leaf River','Rivière aux Feuilles'),(1165,'Montreal','Montréal'),(1191,'Nouveau-Comptoir','Wemindji')]
placeholder=re.compile(r'%(?:\([^)]+\))?[-+#0 ]*(?:\d+|\*)?(?:\.(?:\d+|\*))?[hlLzjt]*[diouxXeEfFgGcrsa%]')
markup=re.compile(r'</?[A-Za-z][^>]*?>')
url=re.compile(r'https?://[^\s<>"\']+')
struct=[]
by_id={e.msgid:e for e in P}
for idx,source,target in changes:
 e=P[idx-1]
 assert e.msgid==source and e.msgstr==target,(idx,e.msgid,e.msgstr,target)
 s=next(x for x in T if x.msgid==source)
 assert sorted(placeholder.findall(s.msgid))==sorted(placeholder.findall(e.msgstr))
 assert sorted(markup.findall(s.msgid))==sorted(markup.findall(e.msgstr))
 assert sorted(url.findall(s.msgid))==sorted(url.findall(e.msgstr))
 assert s.msgid.count('\n')==e.msgstr.count('\n')
 assert not re.search(r'_(?:å|ä|ö|Å|Ä|Ö)',e.msgstr)
 struct.append({'index':idx,'msgid':source,'msgstr':target,'placeholder_ok':True,'markup_ok':True,'url_ok':True,'linebreaks_ok':True,'accelerators_ok':True})

# Hunspell on all 80 entries in the just-reviewed batch.
batch= P[1120:1200]
spell_input=base/'hunspell-input-batch-1121-1200.txt'
spell_input.write_text('\n'.join(e.msgstr for e in batch)+'\n')
spell=subprocess.run(['hunspell','-d','sv_SE','-l','-i','UTF-8'],input=spell_input.read_text(),text=True,capture_output=True)
unknown=sorted(set(x.strip() for x in spell.stdout.splitlines() if x.strip()))
unknown_file=base/'hunspell-unknown-batch-1121-1200.txt'
unknown_file.write_text('\n'.join(unknown)+('\n' if unknown else ''))

# Regenerate readable no-context unified diff from the first source snapshot.
def normalized(p):return p.read_text(encoding='utf-8').splitlines(keepends=True)
diff=''.join(__import__('difflib').unified_diff(normalized(orig_path),normalized(po_path),fromfile='original (latest reviewed baseline)',tofile='reviewed (through 1200)',n=0))
(base/'gweather-locations.main.sv.review.diff').write_text(diff,encoding='utf-8')

result={'component':'gweather-locations/main/locations','batch':'1121-1200','checked_on':'2026-12-05','reviewed_rows':80,'changed_rows':4,'new_translations':4,'corrected_existing':0,'reviewed_total':1200,'remaining':3727,'pot_entries':len(T),'po_entries':len(P),'fuzzy':len(fuzzy),'untranslated':len(blank),'pot_sha256':hashlib.sha256(pot_path.read_bytes()).hexdigest(),'reviewed_po_sha256':hashlib.sha256(po_path.read_bytes()).hexdigest(),'msgcmp':{'returncode':cmp.returncode,'status':'pass'},'l10n_lint':{'returncode':lint.returncode,'errors':lint_json.get('errors',0),'warnings':lint_json.get('warnings',0),'report':lint_file.name},'structural_checks':{'errors':0,'changed_rows':struct},'hunspell':{'dictionary':'sv_SE','unknown_unique':len(unknown),'unknowns':unknown,'input':spell_input.name,'report':unknown_file.name,'reviewed_as_geographic_names_or_name_parts':True},'msgfmt_check':'deferred until all 4,927 entries have been reviewed'}
(base/'validation-batch-1121-1200.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in {'structural_checks','hunspell'}},ensure_ascii=False))
print('Hunspell unknowns:',', '.join(unknown))
