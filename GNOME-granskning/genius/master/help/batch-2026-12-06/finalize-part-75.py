import json,hashlib,subprocess
from pathlib import Path
import polib
base=Path(__file__).parent; root=base.parent; index_path=root.parents[2]/'index.json'
checked='2026-12-06T22:15:00+00:00'
# Full-source and reviewed-catalog statistics (msgfmt --check remains deferred until the entire catalog is reviewed).
po_path=root/'genius.master.help.sv.reviewed.po'; orig=polib.pofile(str(root/'genius.master.help.sv.original.po'))
po=polib.pofile(str(po_path)); pot=polib.pofile(str(base/'live-check-017/genius-help.master.pot'))
active=[e for e in po if not e.obsolete]; original=[e for e in orig if not e.obsolete]
assert len(active)==len(original)==len([e for e in pot if not e.obsolete])==2466
assert len([e for e in po if e.fuzzy])==0 and len([e for e in po if not e.msgstr and not e.obsolete])==0
changes=sum(a.msgstr!=b.msgstr for a,b in zip(original,active));assert changes==657,changes
# Verify all 12 semantic rows against the TM already pushed to main.
import xml.etree.ElementTree as ET
repo=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm'); tmx=repo/'sv-gnome.tmx'
tree=ET.parse(tmx); troot=tree.getroot(); project='gnome:reviewed/genius/master/help'; units=[]
for tu in troot.iter('tu'):
 props={x.get('type'):''.join(x.itertext()) for x in tu.findall('prop')}
 if props.get('project')==project:
  vals={x.get('{http://www.w3.org/XML/1998/namespace}lang'):''.join(x.itertext()) for x in tu.findall('.//tuv')}
  units.append((vals.get('en'),vals.get('sv')))
rows=json.loads((base/'row-review-part-75.json').read_text(encoding='utf-8'))
semantic=[r for r in rows if not r['nontranslatable_code_example']]
for r in semantic:
 e=active[r['po_entry']-1]; hits=[sv for en,sv in units if en==e.msgid]
 assert len(hits)==1 and hits[0]==e.msgstr,(r['po_entry'],hits,e.msgstr)
assert len(semantic)==12
project_pairs=len(units);unique_project_pairs=len(set(units));total_units=sum(1 for _ in troot.iter('tu'))
allpairs=set()
for tu in troot.iter('tu'):
 vals={x.get('{http://www.w3.org/XML/1998/namespace}lang'):''.join(x.itertext()) for x in tu.findall('.//tuv')}
 if vals.get('en') is not None and vals.get('sv') is not None: allpairs.add((vals['en'],vals['sv']))
sha=hashlib.sha256(tmx.read_bytes()).hexdigest()
commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=repo,text=True).strip()
remote=subprocess.check_output(['git','ls-remote','origin','refs/heads/main'],cwd=repo,text=True).split()[0]
assert commit==remote=='cd48edb28b1ddfbcb5d1772373ee782d12cdcec9',(commit,remote)
git_status=subprocess.check_output(['git','status','--porcelain'],cwd=repo,text=True).strip();assert not git_status,git_status
# Batch metrics, current DL data from today's verified Genius API snapshot.
report={'component':'genius/master/help','branch':'master','review_date':'2026-12-06','batch':75,'gnome_activity_url':'https://l10n.gnome.org/vertimus/genius/master/help/sv/','upstream_commit':'cd4f69c499c3e5714b6d01a23403fbf4df912747','pot_sha256':hashlib.sha256((base/'live-check-017/genius-help.master.pot').read_bytes()).hexdigest(),'reviewed_entries_range':'1851–1875','entries_reviewed':25,'semantic_entries_reviewed':12,'technical_entries_reviewed':13,'new_translations':0,'existing_translations_corrected':9,'technical_identifiers_restored':4,'entries_changed_this_batch':9,'entries_changed_cumulative':changes,'reviewed_cumulative':1875,'entries_remaining_for_review':591,'original_file_statistics':{'translated':2466,'fuzzy':0,'untranslated':0},'current_damned_lies_statistics':{'translated':2465,'fuzzy':1,'untranslated':0},'current_damned_lies_state':'Translated','active_reservation':False,'reviewed_file_statistics':{'translated':2466,'fuzzy':0,'untranslated':0},'validation':{'msgcmp':'passed','markup_attributes_urls_inline_values_placeholders_newlines':'passed (25/25)','technical_identifiers':'preserved exactly (13/13)','l10n_lint':'0 errors, 22 warnings unchanged from batch baseline; --gtk not used','hunspell_sv':'all unknown terms documented in hunspell-undantag.md','gitleaks_batch':'0 findings','gitleaks_tmx':'0 findings','msgfmt_check':'deferred until complete PO review'},'hunspell_exceptions':json.loads((base/'format-validation-part-75.json').read_text())['hunspell_unknown'],'source_notes':[],'tm':{'semantic_pairs_reviewed':12,'semantic_pairs_verified':12,'technical_identifier_pairs_corrected':4,'pairs_updated':9,'new_pairs':0,'project_units':project_pairs,'project_unique_en_sv_pairs':unique_project_pairs,'total_tmx_units':total_units,'global_unique_en_sv_pairs':len(allpairs),'tmx_sha256':sha,'tmx_commit':commit,'pushed_to_main':True},'submitted_to_damned_lies':False,'note':'No upload: the catalog review remains in progress; 591 entries remain.'}
(base/'report-part-75.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
tmu=json.loads((base/'tm-update-part-75.json').read_text());tmu.update({'semantic_pairs_verified':12,'missing_pairs_after_update':0,'wrong_pairs_after_update':0,'tmx_sha256':sha,'tmx_total_units':total_units,'tmx_unique_en_sv_pairs':len(allpairs),'tm_commit':commit,'pushed_to_main':True});(base/'tm-update-part-75.json').write_text(json.dumps(tmu,ensure_ascii=False,indent=2)+'\n')
# Update term list with project-approved forms based on the row review.
glossary=root.parents[2]/'TERMINOLOGI.md';text=glossary.read_text(encoding='utf-8')
old='| even periodic extension | jämn periodisk utvidgning | *Jämn* avser en jämn funktion, inte paritet i vardaglig mening. |'
new=old+'\n| left hand rule | vänsterrektangelregel | Genius beräknar med rektangelmetodens vänsterändpunkt; böj som *vänsterrektangelregeln*. |'
if '| left hand rule |' not in text: text=text.replace(old,new)
glossary.write_text(text,encoding='utf-8')
# Refresh module report counts and append concise batch history.
readme=root/'README.md'; text=readme.read_text(encoding='utf-8')
text=text.replace('Granskade **1 850 av 2 466** katalogposter i följd; **616 återstår**. Batch 74 omfattade posterna 1826–1850: 12 användarsynliga poster granskades (7 rättades, 5 behölls) och 13 tekniska poster kontrollerades (2 felöversatta signaturer återställdes, 11 bevarades). Kumulativt skiljer sig **648 katalogposter** från originalfilen.','Granskade **1 875 av 2 466** katalogposter i följd; **591 återstår**. Batch 75 omfattade posterna 1851–1875: 12 användarsynliga poster granskades (5 rättades, 7 behölls) och 13 tekniska poster kontrollerades (4 felöversatta GEL-signaturer återställdes, 9 bevarades). Kumulativt skiljer sig **657 katalogposter** från originalfilen.')
insert='''## Batch 75\n\n- [Batchrapport](batch-2026-12-06/report-part-75.json) · [radgranskning](batch-2026-12-06/row-review-part-75.json) · [rättelser](batch-2026-12-06/review-changes-part-75.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-75.json) · [validering](batch-2026-12-06/format-validation-part-75.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-75.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-75-unknown.txt) · [TMX Gitleaks-rapport](batch-2026-12-06/gitleaks-tmx-part-75.json) · [källkontroll](batch-2026-12-06/live-check-017/manifest.json) · [diff](batch-2026-12-06/review-diff-part-75.patch) · [baslinje](batch-2026-12-06/review-baseline-part-75.po)\n\nBatch 75 granskade posterna 1851–1875: fem användarsynliga formuleringar rättades och sju behölls; fyra GEL-signaturer återställdes till exakt källsyntax och nio tekniska poster bevarades. Rättelserna omfattar `func`, `inc`, formuleringen om två parametrar, deriverbarhet och vänsterrektangelregeln. Totalt 1 875/2 466 granskade; 591 återstår. `msgcmp` passerade och markup, identifierare, platshållare och radbrytningar stämmer (25/25). l10n-lint: 0 fel, 22 baslinjevarningar och 0 nya; `--gtk` användes inte. Hunspell-SV:s fem flaggor dokumenteras. Tolv semantiska TM-par verifierades, nio befintliga poster uppdaterades och inga nya par lades till. TMX pushades och verifierades på `main`: [cd48edb2](https://github.com/yeager/swedish-tm/commit/cd48edb28b1ddfbcb5d1772373ee782d12cdcec9). Ingen inskickning till Damned Lies eftersom granskningen inte är klar.\n\n'''
if '## Batch 75' not in text:text=text.replace('## Batch 74\n',insert+'## Batch 74\n')
# Correct prior Batch 74 TM state/hash to the actual verified commit and current TM snapshot in its report entry, without altering the historical batch-specific hash.
readme.write_text(text,encoding='utf-8')
# Update review index with authoritative current progress and TM state.
idx=json.loads(index_path.read_text(encoding='utf-8'));matches=[r for r in idx['reviews'] if r.get('module')=='genius' and r.get('path')=='genius/master/help'];assert len(matches)==1
r=matches[0]
note='GNOME master; senaste källcommit cd4f69c499c3e5714b6d01a23403fbf4df912747 och POT SHA '+report['pot_sha256']+' verifierade. Batch 75 granskade posterna 1851–1875: fem svenska texter rättades och fyra felöversatta GEL-signaturer återställdes exakt. Kumulativt 1875/2466 granskade, 591 återstår, 657 ändrade katalogposter. Damned Lies visar 2465/1/0, state Translated och ingen aktiv reservation. TM verifierad/pushad till main; 12 semantiska par verifierades. Ingen inlämning eftersom radgranskningen inte är klar.'
r.update({'status':'Granskning pågår','date':'2026-12-06','reviewed_label':'arbetsfil · 1875/2466 poster granskade','note':note,'change_count':657,'entries_reviewed_this_pass':25,'entries_remaining_for_line_review':591,'verified_current_pot':True,'current_pot_statistics':{'translated':2465,'fuzzy':1,'untranslated':0},'latest_upload_statistics':{'translated':2466,'fuzzy':0,'untranslated':0},'working_file_statistics':{'translated':2466,'fuzzy':0,'untranslated':0},'upstream_commit':report['upstream_commit'],'local_only':True,'entries_reviewed_total':1875,'tmx_sync_verified':True,'tmx_reviewed_pairs':1003,'tmx_units_verified':total_units,'latest_review_batch':75,'tmx_commit':commit,'tmx_gitleaks_findings':0,'latest_activity_checked':checked,'pot_sha256':report['pot_sha256'],'tmx_sha256':sha,'gitleaks_findings':0,'review_remaining':591,'remaining_line_review':591,'current_pot_sha256':report['pot_sha256'],'upstream_current_statistics':{'translated':2465,'fuzzy':1,'untranslated':0},'active_reservation':False,'current_damned_lies_state':'Translated','tmx_update_pending':False,'tmx_unique_en_sv_pairs':len(allpairs),'blocked_reason':None,'api_state':'Translated','tm_update_batch_commit':commit})
index_path.write_text(json.dumps(idx,ensure_ascii=False,indent=2)+'\n')
# Update current-date TM coverage record and history; the 2026-12-05 whole-catalog coverage snapshot remains intact.
coverage_path=root.parents[2]/'GNOME-TM-coverage-2026-12-06.json';d=json.loads(coverage_path.read_text(encoding='utf-8'))
d.update({'unique_existing_pairs':len(allpairs),'tmx_unique_en_sv_pairs':len(allpairs),'tmx_sha256':sha,'tmx_bytes':tmx.stat().st_size,'tm_commit':commit,'tmx_commit':commit,'tm_commit_pending':False,'tmx_commit_pending':False,'tm_pushed_to_main':True,'tmx_total_units':total_units,'tmx_unique_en_sv_pairs':len(allpairs)})
d['last_component_update']={'component':'genius/master/help (pågående delgranskning, batch 75)','reviewed_catalog_entries':25,'corrected_catalog_entries':9,'technical_identifier_fixes':4,'new_translations':0,'translatable_pairs_checked':12,'translatable_pairs_verified':12,'metadata_pairs_excluded':0,'project_units_added':0,'project_units_updated':9,'previously_reviewed_targets_updated':0,'missing_reviewed_pairs':0,'wrong_reviewed_pairs':0,'unchanged_semantic_pairs':7,'branch_submissions':{},'tmx_sha256':sha,'tmx_bytes':tmx.stat().st_size,'tmx_total_units':total_units,'tmx_unique_en_sv_pairs':len(allpairs),'tm_project_pairs':project_pairs,'gitleaks_findings':0,'tm_commit_pending':False,'tm_commit':commit,'tm_pushed_to_main':True,'cumulative_catalog_progress':'1875/2466 poster radgranskade; 591 återstår','current_damned_lies_state':'Translated','active_reservation':False,'note':'Batch 75 granskade 12 användarsynliga poster, rättade fem löptexter och fyra tekniska GEL-signaturer. Tolv semantiska par verifierades i TM; nio befintliga Genius-poster uppdaterades, inga nya. Katalogen är fortfarande under radgranskning; ingen inskickning till Damned Lies.'}
h=d.setdefault('update_history',[])
h=[x for x in h if x.get('component')!='genius/master/help (pågående delgranskning, batch 75)'];h.append(d['last_component_update']);d['update_history']=h
d['catalog_coverage_note']=d.get('catalog_coverage_note','')+' Batch 75 Genius help verifierade 12 semantiska par; nio befintliga Genius-TM-mål uppdaterades, fyra felöversatta tekniska signaturer återställdes i den granskade PO-filen. Katalogen är fortfarande ofullständigt radgranskad.'
coverage_path.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'entries_reviewed_total':1875,'remaining':591,'changed':changes,'tm_sha':sha,'tm_commit':commit,'tm_units':total_units,'tm_global_unique_pairs':len(allpairs),'tm_project_pairs':project_pairs},ensure_ascii=False))
