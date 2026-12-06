import hashlib,json,re,shutil,subprocess,xml.etree.ElementTree as ET
from pathlib import Path
import polib
base=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205')
g=base/'GNOME-granskning'; c=g/'genius/master/help'; b=c/'batch-2026-12-06'
tm=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-gnome.tmx')
read=lambda p:json.loads(p.read_text())
write=lambda p,d:p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
# Confirm actual TM state from the shared TM checkout and remote.
tmrepo=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm')
commit=subprocess.check_output(['git','-C',str(tmrepo),'rev-parse','HEAD'],text=True).strip()
remote=subprocess.check_output(['git','-C',str(tmrepo),'ls-remote','origin','refs/heads/main'],text=True).split()[0]
assert commit==remote=='be34b514c98b8e71863529dd881cb43d1162e175'
ET.parse(tm); tmbytes=tm.read_bytes(); tmhash=hashlib.sha256(tmbytes).hexdigest()
units=0; pairs=set(); project_pairs={}
for _,el in ET.iterparse(tm,events=('end',)):
 if el.tag=='tu':
  units+=1; en=sv=None; project=''
  for prop in el.findall('prop'):
   if prop.attrib.get('type')=='project': project=prop.text or ''
  for tuv in el.findall('tuv'):
   lang=tuv.attrib.get('{http://www.w3.org/XML/1998/namespace}lang'); seg=tuv.findtext('seg') or ''
   if lang=='en': en=seg
   elif lang=='sv': sv=seg
  if en is not None and sv is not None: pairs.add((en,sv))
  if project=='gnome:reviewed/genius/master/help' and en is not None: project_pairs[en]=sv
  el.clear()
rows=read(b/'row-review-part-19.json')
semantic=[r for r in rows if not r['nontranslatable_code_example']]
assert len(rows)==25 and len(semantic)==16 and sum(r['changed'] for r in semantic)==12
assert all(project_pairs.get(r['msgid'])==r['proposed'] for r in semantic)
tmr=read(b/'tm-update-part-19.json')
tmr.update({'tmx_sha256':tmhash,'tmx_bytes':len(tmbytes),'tmx_total_units':units,'tmx_unique_en_sv_pairs':len(pairs),'tm_project_pairs_verified':16,'tm_project_pairs_updated':12,'new_pairs_added':1,'missing_pairs':0,'wrong_pairs':0,'gitleaks_findings':0,'commit':commit,'pushed_to_main':True,'remote_main_verified':True,'cumulative_reviewed_semantic_pairs':326})
write(b/'tm-update-part-19.json',tmr)
# Rebuild the human-readable cumulative diff and prove it recreates the reviewed file.
d=subprocess.run(['diff','-u','--label','a/genius.master.help.sv.original.po','--label','b/genius.master.help.sv.reviewed.po',str(c/'genius.master.help.sv.original.po'),str(c/'genius.master.help.sv.reviewed.po')],text=True,capture_output=True)
assert d.returncode==1
(c/'genius.master.help.sv.review.diff').write_text(d.stdout)
work=b/'diff-check-work'
if work.exists(): shutil.rmtree(work)
work.mkdir(); shutil.copyfile(c/'genius.master.help.sv.original.po',work/'genius.master.help.sv.original.po')
p=subprocess.run(['patch','--batch','-p1'],cwd=work,input=d.stdout,text=True,capture_output=True)
assert p.returncode==0,(p.stdout,p.stderr)
assert (work/'genius.master.help.sv.original.po').read_bytes()==(c/'genius.master.help.sv.reviewed.po').read_bytes()
shutil.rmtree(work)
validation=read(b/'format-validation-part-19.json')
manifest=read(b/'live-check-010/manifest.json')
validation.update({'unified_diff_patch_dry_run':'passed','git_diff_check':'Passed for reviewed PO and report files. The unified diff retains pre-existing blank whitespace lines and is validated by exact patch reconstruction.','component_gitleaks_findings':0,'tmx_gitleaks_findings':0,'tmx_xml_parse':'passed','tmx_total_units':units,'tmx_unique_en_sv_pairs':len(pairs),'tmx_sha256':tmhash,'tm_project_pairs_verified':16,'tm_project_pairs_updated':12,'tm_project_pairs_added':1,'tmx_update_commit':commit,'tmx_update_pushed_to_main':True,'tmx_update_remote_verified':True,'latest_live_snapshot_checked_utc':manifest.get('checked_at_utc',manifest.get('checked_at')),'l10n_lint_detail_report':'l10n-lint-reviewed-part-19.json','hunspell_exceptions_file':'../../hunspell-undantag.md','l10n_lint_removed_finding':'number-range dash warning for 1-9; corrected to 1–9','submitted_to_damned_lies':False})
write(b/'format-validation-part-19.json',validation)
part=read(b/'report-part-18.json')
part['review_progress']={'rows_reviewed_this_batch':25,'user_facing_strings_reviewed':16,'translations_changed_this_batch':12,'user_facing_strings_left_unchanged':4,'code_examples_reviewed_and_left_unchanged':9,'rows_reviewed_cumulative':475,'catalog_entries':2466,'rows_remaining':1991,'translations_changed_cumulative':233,'submitted_to_damned_lies':False}
part['changed_entries']=[{'po_entry':r['po_entry'],'msgid':r['msgid'],'current':r['current'],'proposed':r['proposed']} for r in rows if r['changed']]
part['validation']={'latest_pot_matches_archived':True,'msgcmp':'passed','msgfmt_check':'deferred_until_catalog_review_complete','local_po_statistics':validation['local_po_statistics'],'l10n_lint':{'errors':0,'warnings':53,'new_findings_vs_previous_batch':0,'removed_findings_vs_previous_batch':1,'removed_finding':'number-range dash warning for 1-9; corrected to 1–9','exit_status':1,'gtk_used':False},'markup_and_placeholders':'passed','protected_inline_values':'passed; markup tags, literal values, application names and GEL identifiers preserved','newline_check':'passed','hunspell':{'dictionary':'sv_SE','unknown_words':validation['hunspell_unknown_words'],'documented_exceptions':validation['hunspell_documented_exceptions']},'gitleaks':{'component':0,'tmx':0},'unified_diff_patch_dry_run':'passed','git_diff_check':validation['git_diff_check'],'submitted_to_damned_lies':False,'reservation_status':'Ingen inlämning; Genius help är fortfarande under granskning.'}
part['tm_update']=tmr
part['notes']=['Ingen inlämning till Damned Lies; Genius help är inte färdiggranskad.','Dagens verifierade POT/PO, aktivitetssida, upstream-master och genius.xml är oförändrade sedan live-check-010; kataloginventeringen hämtades inte om.','Batch 19 granskade posterna 451–475: 16 användarsynliga par granskades (12 rättades, 4 behölls). Nio GEL-kodexempel lämnades oförändrade.','Källans syntax, identifierare, DocBook-markup, inline-värden och radbrytningar bevarades.','l10n-lint --language sv: 0 fel, 53 varningar; inga nya fynd och en varning borttagen genom att rätta 1-9 till 1–9. --gtk användes inte. Hunspell sv_SE flaggade fyra facktermer som dokumenterats i undantagslistan.','Gitleaks fann 0 hemligheter i Genius-arkivet och TMX. GNOME-TM verifierade 16 Genius-par och uppdaterade 12, med en ny post; nio kodexempel exkluderades. TMX: 309 973 TU och 163 545 unika EN–SV-par; push verifierad på main.','msgfmt --check körs först när hela katalogen är radgranskad.']
write(b/'report-part-19.json',part)
main=read(b/'report.json')
orig=polib.pofile(str(c/'genius.master.help.sv.original.po')); new=polib.pofile(str(c/'genius.master.help.sv.reviewed.po'))
old={(e.msgid,e.msgctxt):e for e in orig if not e.obsolete}
assert old.keys()=={(e.msgid,e.msgctxt) for e in new if not e.obsolete}
changed=[{'po_entry':i,'msgid':e.msgid,'current':old[(e.msgid,e.msgctxt)].msgstr,'proposed':e.msgstr} for i,e in enumerate(new,1) if not e.obsolete and old[(e.msgid,e.msgctxt)].msgstr!=e.msgstr]
assert len(changed)==233
main.update({'review_progress':part['review_progress'],'changed_entries':changed,'last_completed_batch':19,'last_batch_report':'report-part-19.json','batches':list(range(1,20)),'validation':part['validation'],'tm_update':tmr})
main['notes']=[x for x in main.get('notes',[]) if not x.startswith('Batch 19:')]
main['notes'].append('Batch 19: posterna 451–475 granskades; 12 översättningar rättades och 4 behölls, 9 kodexempel lämnades oförändrade. 475/2466 poster granskade i följd; 1991 återstår; 233 poster skiljer sig från originalfilen.')
write(b/'report.json',main)
# Module report and index.
readme=(c/'README.md').read_text()
readme=re.sub(r'Granskade \*\*450 av 2 466\*\* katalogposter i följd; \*\*2 016 återstår\*\*\. Batch 18 omfattade posterna 426–450: 15 användarsynliga par granskades \(12 rättades, 3 behölls\), 8 kodexempel lämnades oförändrade och 2 återställdes till källans funktionsnamn och filnamn\. Kumulativt skiljer sig \*\*221 katalogposter\*\* från originalfilen\.', 'Granskade **475 av 2 466** katalogposter i följd; **1 991 återstår**. Batch 19 omfattade posterna 451–475: 16 användarsynliga par granskades (12 rättades, 4 behölls), och 9 kodexempel lämnades oförändrade. Kumulativt skiljer sig **233 katalogposter** från originalfilen.',readme,count=1)
section='## Batch 19\n\n- [Batchrapport](batch-2026-12-06/report-part-19.json) · [radgranskning](batch-2026-12-06/row-review-part-19.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-19.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-19.json) · [validering](batch-2026-12-06/format-validation-part-19.json) · [l10n-lint-resultat](batch-2026-12-06/l10n-lint-reviewed-part-19.json) · [Gitleaks](batch-2026-12-06/gitleaks-genius-part-19.json) · [stavningsindata](batch-2026-12-06/hunspell-input-part-19.txt) · [stavningsflaggningar](batch-2026-12-06/hunspell-part-19-unknown.txt) · [baslinje före batch](batch-2026-12-06/review-baseline-part-19.po)\n\n'
if '## Batch 19\n' not in readme: readme=readme.replace('## Batch 18\n',section+'## Batch 18\n',1)
readme=readme.replace('`l10n-lint --language sv`: 0 fel, 54 varningar. Batch 18 tillförde en avsiktlig `source-equals-translation`-varning för kodexemplet i post 450, där filnamnet bevaras exakt; inga andra fynd tillkom eller togs bort. `--gtk` användes inte.','`l10n-lint --language sv`: 0 fel, 53 varningar. Batch 19 gav inga nya fynd och tog bort varningen om talintervallet 1-9 genom att skriva 1–9. `--gtk` användes inte.')
readme=readme.replace('Batch 18 gav inga Hunspell-flaggningar.','Batch 18 gav inga Hunspell-flaggningar. Batch 19 flaggade `Konjugattransponat`, `komplexkonjugerade`, `konjugattransponat` och `transponatoperator`; matematiktermerna är kontrollerade och dokumenterade i [undantagslistan](hunspell-undantag.md).')
readme=re.sub(r'Batch 18 verifierade .*? Se \[TM-uppdateringsrapporten\]\(batch-2026-12-06/tm-update-part-18.json\)\.',f'Batch 19 verifierade 16 Genius-specifika strängpar och uppdaterade 12; en ny TM-post lades till. Nio kodexempel exkluderades. TMX: {units} TU och {len(pairs)} unika EN–SV-par. Gitleaks: 0 fynd. TMX pushades och verifierades på `main`: [`{commit[:12]}`](https://github.com/yeager/swedish-tm/commit/{commit}). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-19.json).',readme,count=1,flags=re.S)
(c/'README.md').write_text(readme)
idx=read(g/'index.json')
for m in idx['reviews']:
 if m.get('path')=='genius/master/help':
  m.update({'reviewed_label':'arbetsfil · 475/2466 poster granskade','change_count':233,'entries_reviewed_this_pass':25,'entries_remaining_for_line_review':1991,'entries_reviewed_total':475,'latest_review_batch':19,'note':'Senaste POT/PO, aktivitetssida, upstream-master och genius.xml verifierades 2026-12-06; live-check-010 är fortsatt aktuell. Batch 19: 25 poster granskade; 12 användarsynliga översättningar rättade, 4 behölls och 9 kodexempel lämnades oförändrade. Kumulativt 475/2466 poster granskade, 1991 återstår; 233 poster skiljer sig från originalfilen. Damned Lies visar 2465 översatta, 1 fuzzy och 0 oöversatta. Ingen inlämning eftersom radgranskningen inte är färdig.','tmx_sync_verified':True,'tmx_reviewed_pairs':326,'tmx_units_verified':units})
write(g/'index.json',idx)
# Update both inventory formats from the same authoritative summary.
md=g/'gnome-sv-inventory.md'; lines=md.read_text().splitlines(); hits=[i for i,line in enumerate(lines) if '[genius](https://l10n.gnome.org/vertimus/genius/master/help/sv/)' in line]; assert len(hits)==1
lines[hits[0]]='| Dokumentation | Default (71% translated) | [genius](https://l10n.gnome.org/vertimus/genius/master/help/sv/) | master | 2465 | 1 | 0 | Behöver arbete |  | 233 | Granskning pågår (2026-12-06): Senaste POT/PO, aktivitetssida, upstream-master och genius.xml verifierades; dagens live-check gäller fortfarande. Batch 19: 25 poster granskade, 12 användarsynliga översättningar rättade, 4 behölls och 9 GEL-kodexempel lämnades oförändrade. Kumulativt 475/2466 poster granskade, 1991 återstår; 233 poster skiljer sig från originalfilen. Damned Lies visar 2465 översatta, 1 fuzzy och 0 oöversatta. Ej inskickad: katalogen är inte färdiggranskad. [original](genius/master/help/genius.master.help.sv.original.po), [arbetsfil · 475/2466 poster granskade](genius/master/help/genius.master.help.sv.reviewed.po), [diff](genius/master/help/genius.master.help.sv.review.diff), [rapport](genius/master/help/README.md) |'
md.write_text('\n'.join(lines)+'\n')
htmlp=g/'gnome-sv-inventory.html'; html=htmlp.read_text(); pattern=re.compile(r'<tr\b[^>]*>.*?</tr>',re.S); seen=[0]
def replace_row(m):
 row=m.group(0)
 if 'href="https://l10n.gnome.org/vertimus/genius/master/help/sv/"' not in row:return row
 seen[0]+=1
 row=row.replace('data-sort="221" data-key="changes">221','data-sort="233" data-key="changes">233')
 row=row.replace('arbetsfil · 450/2466 poster granskade','arbetsfil · 475/2466 poster granskade')
 row=row.replace('Batch 18: 25 poster granskade, 12 användarsynliga översättningar rättade, 3 behölls, 8 GEL-kodexempel lämnades oförändrade och 2 exempel återställdes till källans funktionsnamn och filnamn. Kumulativt 450/2466 poster granskade, 2016 återstår; 221 poster skiljer sig från originalfilen.','Batch 19: 25 poster granskade, 12 användarsynliga översättningar rättade, 4 behölls och 9 GEL-kodexempel lämnades oförändrade. Kumulativt 475/2466 poster granskade, 1991 återstår; 233 poster skiljer sig från originalfilen.')
 return row
html,n=pattern.subn(replace_row,html); assert n>0 and seen[0]==1 and 'Batch 19: 25 poster granskade' in html; htmlp.write_text(html)
# Copy the latest report pair to the user's local report directory.
local=Path('/home/yeager/Dokument/ChatGPT/l10n/reports'); local.mkdir(parents=True,exist_ok=True)
shutil.copy2(g/'gnome-sv-inventory.html',local/'gnome-sv-inventory.html'); shutil.copy2(g/'gnome-sv-inventory.md',local/'gnome-sv-inventory.md')
print(json.dumps({'tm_commit':commit,'tm_units':units,'tm_unique_pairs':len(pairs),'tm_reviewed_pairs':326,'reviewed':475,'remaining':1991,'changed':233,'report_copy':str(local)},ensure_ascii=False))
