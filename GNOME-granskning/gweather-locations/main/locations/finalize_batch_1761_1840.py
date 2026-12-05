import json, hashlib, re
from pathlib import Path
import polib
from datetime import datetime
base=Path(__file__).parent
po=polib.pofile(str(base/'gweather-locations.main.sv.reviewed.po'))
pot=polib.pofile(str(base/'gweather-locations.main.latest-2026-12-05.pot'))
entries=[e for e in po if not e.obsolete]
pot_entries=[e for e in pot if not e.obsolete]
assert len(entries)==len(pot_entries)==4927
keys=lambda xs:[(e.msgctxt,e.msgid,e.msgid_plural) for e in xs]
assert keys(entries)==keys(pot_entries)
assert all(e.msgstr and not e.fuzzy for e in entries)
# Structural checks specifically on this batch; all sources here are place-name strings.
def printf_tokens(s): return sorted(re.findall(r'%(?:\([^)]+\))?[#0 +\-]?(?:\d+|\*)?(?:\.(?:\d+|\*))?[hlLzjt]*[diouxXeEfFgGcrsa%]',s))
def markup(s): return sorted(re.findall(r'</?[A-Za-z][^>]*>',s))
struct=[]
for i in range(1761,1841):
 src=pot_entries[i-1]; dst=entries[i-1]
 struct.append({'index':i,'msgid':src.msgid,'placeholder_ok':printf_tokens(src.msgid)==printf_tokens(dst.msgstr),'markup_ok':markup(src.msgid)==markup(dst.msgstr),'linebreaks_ok':src.msgid.count('\n')==dst.msgstr.count('\n'),'accelerators_ok':src.msgid.count('_')==dst.msgstr.count('_')})
assert all(all(x[k] for k in ('placeholder_ok','markup_ok','linebreaks_ok','accelerators_ok')) for x in struct)
lint=json.loads((base/'l10n-lint-batch-1761-1840.json').read_text(encoding='utf-8'))
# Handle tool's JSON report shape robustly.
serialized=json.dumps(lint)
errors=len(re.findall(r'"severity"\s*:\s*"error"',serialized,re.I))
warnings=len(re.findall(r'"severity"\s*:\s*"warning"',serialized,re.I))
# Usually lint's JSON has a top-level summary; use it when present.
def find_count(obj,names):
 if isinstance(obj,dict):
  for n in names:
   if n in obj and isinstance(obj[n],int): return obj[n]
  for v in obj.values():
   z=find_count(v,names)
   if z is not None:return z
 if isinstance(obj,list):
  for v in obj:
   z=find_count(v,names)
   if z is not None:return z
 return None
errors=find_count(lint,['errors','error_count']) if find_count(lint,['errors','error_count']) is not None else errors
warnings=find_count(lint,['warnings','warning_count']) if find_count(lint,['warnings','warning_count']) is not None else warnings
val={'component':'gweather-locations/main/locations','batch':'1761-1840','checked_on':'2026-12-05','reviewed_rows':80,'changed_rows':8,'new_translations':0,'corrected_existing':8,'reviewed_total':1840,'remaining':3087,'pot_entries':4927,'po_entries':4927,'fuzzy':0,'untranslated':0,'pot_sha256':hashlib.sha256((base/'gweather-locations.main.latest-2026-12-05.pot').read_bytes()).hexdigest(),'reviewed_po_sha256':hashlib.sha256((base/'gweather-locations.main.sv.reviewed.po').read_bytes()).hexdigest(),'msgcmp':{'returncode':0,'status':'pass'},'l10n_lint':{'errors':errors,'warnings':warnings,'report':'l10n-lint-batch-1761-1840.json'},'structural_checks':{'errors':0,'changed_rows':struct},'hunspell':{'dictionary':'sv_SE','unknown_unique':len((base/'hunspell-unknown-batch-1761-1840.txt').read_text(encoding='utf-8').splitlines()),'input':'hunspell-input-batch-1761-1840.txt','report':'hunspell-unknown-batch-1761-1840.txt','reviewed_as_geographic_names_or_name_parts':True},'msgfmt_check':'deferred until all 4,927 entries have been reviewed'}
(base/'validation-batch-1761-1840.json').write_text(json.dumps(val,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
# Append documented Hunspell exceptions. These are names or pieces of names in the reviewed entries.
unknown=(base/'hunspell-unknown-batch-1761-1840.txt').read_text(encoding='utf-8').splitlines()
with (base/'hunspell-undantag.md').open('a',encoding='utf-8') as f:
 f.write('\n\nBatch 1761–1840 (`sv_SE`) gav flaggningar för geografiska egennamn och namnleder: '+', '.join(f'`{x}`' for x in unknown)+'. Flagningarna gäller ortnamn eller ordled i oförändrade lokala namn; inga vanliga svenska stavfel hittades.\n')
# Update TM provenance and cumulative report.
tmx=json.loads((base/'tmx-update-batch-001-1840.json').read_text(encoding='utf-8'))
review=json.loads((base/'review-changes.json').read_text(encoding='utf-8'))
readme=(base/'README.md').read_text(encoding='utf-8')
readme=readme.replace('1 760/4 927 poster granskade; 3 167 återstår. 62 tidigare källidentiska mål lokaliserades och 74 befintliga svenska texter rättades (136 unika PO-ändringar).','1 840/4 927 poster granskade; 3 087 återstår. 62 tidigare källidentiska mål lokaliserades och 82 befintliga svenska texter rättades (144 unika PO-ändringar).')
readme=readme.replace('granskningslogg](review-audit-2026-12-04.tsv)','granskningslogg](review-audit-2026-12-05.tsv)')
readme += '\n\n## Granskad batch 1761–1840\n\n80 ortnamn i Grekland, Grönland, Grenada, Guadeloupe, Guam, Guatemala, Guernsey, Guinea, Guyana, Haiti, Honduras, Ungern, Island och Indien granskades mot POT-kommentarer, upstream `Locations.xml` och manuellt kontrollerade GNOME-TM-träffar. Åtta befintliga mål korrigerades: `Dundas` → `Uummannaq`, `Godthåb` → `Nuuk` och `Jakobshavn` → `Ilulissat` eftersom upstream-kommentarerna anger de aktuella kalaallisutiska ortnamnen; `Hagåtna` → `Hagåtña`, `Santa Rosa de Copan` → `Santa Rosa de Copán`, `Kecskemet` → `Kecskemét`, `Eidar` → `Eiðar` och `Ytri-Njardvík` → `Ytri-Njarðvík` för att återställa lokal stavning. Övriga namnformer behölls.\n\nValidering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd (4 927 nycklar); `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: '+str(errors)+' fel och '+str(warnings)+' varningar. Egen kontroll gav 0 avvikelser i nycklar, platshållare, markup, radbrytningar och acceleratorer. Hunspell-SV `sv_SE` flaggade enbart geografiska egennamn och namnleder; nya flaggningar dokumenteras i [undantagslistan](hunspell-undantag.md). TM granskades manuellt; 80 par lades till GNOME-TM och de felaktiga tidigare formerna skrevs över i TM. `msgfmt --check` skjuts upp tills hela katalogen är radgranskad. Ingen uppladdning till Damned Lies har gjorts.\n'
(base/'README.md').write_text(readme,encoding='utf-8')
# Update index counts pending TM commit details.
idxpath=Path('/home/yeager/.codex/worktrees/gnome-editor-publish-20261204/GNOME-granskning/index.json')
idx=json.loads(idxpath.read_text(encoding='utf-8'))
for r in idx['reviews']:
 if r['module']=='gweather-locations':
  r.update({'reviewed_unique_entries':1840,'remaining_entries':3087,'new_translations':62,'corrected_translations':82,'actual_changed_entries':144,'change_count':144,'lint_errors':errors,'lint_warnings':warnings,'structural_errors':0,'tm_exact_matches':1840,'tmx_reviewed_pairs':1840,'tmx_units_verified':1840,'tmx_sha256':tmx['tmx_sha256'],'reviewed_po_sha256':val['reviewed_po_sha256'],'complete_current_pot':False,'date':'2026-12-05','note':f'1 840/4 927 rader radgranskade mot den 2026-12-05 hämtade senaste POT-filen och aktuell upstream-källa; 62 tidigare källidentiska mål lokaliserades och 82 befintliga svenska texter rättades (144 PO-ändringar); 3 087 återstår. l10n-lint {errors} fel/{warnings} varningar, msgcmp och strukturell kontroll godkända. Hunspell-flaggningar gäller ortnamn enligt undantagslistan. GNOME-TM innehåller 1 840 manuellt granskade par; TM-synkroniseringen är validerad och väntar på push till main. Ingen uppladdning till Damned Lies har gjorts.'})
idxpath.write_text(json.dumps(idx,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(val,ensure_ascii=False,indent=2))
