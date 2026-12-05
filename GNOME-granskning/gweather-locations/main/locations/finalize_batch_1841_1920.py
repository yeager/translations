import json, hashlib, re
from pathlib import Path
import polib
base=Path(__file__).parent
po=polib.pofile(str(base/'gweather-locations.main.sv.reviewed.po')); pot=polib.pofile(str(base/'gweather-locations.main.latest-2026-12-05.pot'))
entries=[e for e in po if not e.obsolete]; sources=[e for e in pot if not e.obsolete]
assert len(entries)==len(sources)==4927
keys=lambda xs:[(e.msgctxt,e.msgid,e.msgid_plural) for e in xs]
assert keys(entries)==keys(sources) and all(e.msgstr and not e.fuzzy for e in entries)
checks=[]
def fmt(s): return sorted(re.findall(r'%(?:\([^)]+\))?[#0 +\-]?(?:\d+|\*)?(?:\.(?:\d+|\*))?[hlLzjt]*[diouxXeEfFgGcrsa%]',s))
def tags(s): return sorted(re.findall(r'</?[A-Za-z][^>]*>',s))
for i in range(1841,1921):
 s,t=sources[i-1],entries[i-1]
 checks.append({'index':i,'msgid':s.msgid,'placeholder_ok':fmt(s.msgid)==fmt(t.msgstr),'markup_ok':tags(s.msgid)==tags(t.msgstr),'linebreaks_ok':s.msgid.count('\n')==t.msgstr.count('\n'),'accelerators_ok':s.msgid.count('_')==t.msgstr.count('_')})
assert all(all(x[k] for k in ('placeholder_ok','markup_ok','linebreaks_ok','accelerators_ok')) for x in checks)
lint=json.loads((base/'l10n-lint-batch-1841-1920.json').read_text(encoding='utf-8'))
assert lint.get('errors')==0 and lint.get('warnings')==0
review=json.loads((base/'review-changes.json').read_text(encoding='utf-8'))
assert review['reviewed_unique_entries']==1920 and review['corrected_existing']==84 and review['actual_changed_entries']==146
unknown=(base/'hunspell-unknown-batch-1841-1920.txt').read_text(encoding='utf-8').splitlines()
with (base/'hunspell-undantag.md').open('a',encoding='utf-8') as f:
 f.write('\n\nBatch 1841–1920 (`sv_SE`) gav flaggningar för indiska och indonesiska ortnamn eller namnleder: '+', '.join(f'`{x}`' for x in unknown)+'. Alla flaggningar är egennamn eller delar av lokala ortnamn; inga vanliga svenska stavfel hittades.\n')
sha=hashlib.sha256((base/'gweather-locations.main.sv.reviewed.po').read_bytes()).hexdigest()
val={'component':'gweather-locations/main/locations','batch':'1841-1920','checked_on':'2026-12-05','reviewed_rows':80,'changed_rows':2,'new_translations':0,'corrected_existing_in_batch':0,'follow_up_corrections_to_prior_rows':2,'reviewed_total':1920,'remaining':3007,'pot_entries':4927,'po_entries':4927,'fuzzy':0,'untranslated':0,'pot_sha256':hashlib.sha256((base/'gweather-locations.main.latest-2026-12-05.pot').read_bytes()).hexdigest(),'reviewed_po_sha256':sha,'msgcmp':{'returncode':0,'status':'pass'},'l10n_lint':{'errors':0,'warnings':0,'entries_checked':lint.get('entries_checked'),'report':'l10n-lint-batch-1841-1920.json'},'structural_checks':{'errors':0,'reviewed_rows':80,'checks':checks},'hunspell':{'dictionary':'sv_SE','unknown_unique':len(unknown),'input':'hunspell-input-batch-1841-1920.txt','report':'hunspell-unknown-batch-1841-1920.txt','reviewed_as_geographic_names_or_name_parts':True},'tmx':{'reviewed_pairs':1920,'units_added':80,'prior_reviewed_targets_updated':2,'generic_targets_updated':2,'sha256':'e583a64cbc4d0339a0af978969598efe560d50678d7436b657eec6254f563c26','pushed':False},'msgfmt_check':'deferred until all 4,927 entries have been reviewed'}
(base/'validation-batch-1841-1920.json').write_text(json.dumps(val,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
# Update summary and append batch report.
readme=(base/'README.md').read_text(encoding='utf-8')
readme=readme.replace('1 840/4 927 poster granskade; 3 087 återstår. 62 tidigare källidentiska mål lokaliserades och 82 befintliga svenska texter rättades (144 unika PO-ändringar).','1 920/4 927 poster granskade; 3 007 återstår. 62 tidigare källidentiska mål lokaliserades och 84 befintliga svenska texter rättades (146 unika PO-ändringar).')
readme=readme.replace('Damned Lies verifierad efter granskning:** aktivitetssidan hämtad 2026-12-04 visar','Damned Lies verifierad efter granskning:** aktivitetssidan hämtad 2026-12-05 visar')
readme=readme.replace('TM granskades manuellt; 80 par lades till GNOME-TM. `msgfmt --check`','TM granskades manuellt; 80 par lades till GNOME-TM. `msgfmt --check`')
readme+='\n\n## Granskad batch 1841–1920\n\n80 ortnamn i Indien och Indonesien granskades mot aktuell POT, källkommentarer, upstream `Locations.xml` och manuellt kontrollerade GNOME-TM-träffar. De flesta namnformer behölls. Vid efterkontroll av de indiska källkommentarerna rättades två tidigare granskade poster: `Bangalore` → `Bengaluru` (källkommentaren anger att Bengaluru är det nya namnet) och `Benares` → `Varanasi` (Benares anges som traditionellt engelskt namn). `Banjar Baru` var redan korrekt översatt som `Banjarbaru` och räknas inte som ändring. Nutida namnformer styrks av [Karnataka-regeringen](https://bengaluruwest.karnataka.gov.in/about-gba), [distriktet Varanasi](https://varanasi.nic.in/) och [Banjarbarus kommun](https://banjarbarukota.go.id/).\n\nValidering mot POT hämtad 2026-12-05: `msgcmp --use-fuzzy` godkänd (4 927 nycklar); `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 0 varningar. Egen kontroll gav 0 avvikelser i nycklar, platshållare, markup, radbrytningar och acceleratorer. Hunspell-SV `sv_SE` flaggade enbart ortnamn och namnleder; nya flaggningar dokumenteras i [undantagslistan](hunspell-undantag.md). GNOME-TM uppdaterades med 80 nya par och två tidigare granskade mål skrevs över. `msgfmt --check` körs först när alla 4 927 poster granskats. Ingen uppladdning till Damned Lies har gjorts.\n'
(base/'README.md').write_text(readme,encoding='utf-8')
# Update full inventory metadata.
idx=Path('/home/yeager/.codex/worktrees/gnome-editor-publish-20261204/GNOME-granskning/index.json')
data=json.loads(idx.read_text(encoding='utf-8'))
for r in data['reviews']:
 if r['module']=='gweather-locations':
  r.update({'reviewed_unique_entries':1920,'remaining_entries':3007,'new_translations':62,'corrected_translations':84,'actual_changed_entries':146,'change_count':146,'lint_errors':0,'lint_warnings':0,'structural_errors':0,'tm_exact_matches':1920,'tmx_reviewed_pairs':1920,'tmx_units_verified':1920,'tmx_sha256':'e583a64cbc4d0339a0af978969598efe560d50678d7436b657eec6254f563c26','reviewed_po_sha256':sha,'complete_current_pot':False,'date':'2026-12-05','tmx_sync_verified':True,'tmx_pushed_to_main':False,'note':'1 920/4 927 rader radgranskade mot senast hämtade POT och upstream. 62 källidentiska texter lokaliserades och 84 befintliga svenska texter korrigerades (146 ändrade poster); 3 007 återstår. Eftergranskning korrigerade Bengaluru och Varanasi enligt källkommentarerna. l10n-lint 0/0, msgcmp och strukturella kontroller godkända. Hunspell-flaggningar gäller ortnamn. GNOME-TM har 1 920 granskade par; TM-push väntar. Ingen uppladdning till Damned Lies.'})
idx.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(val,ensure_ascii=False,indent=2))
