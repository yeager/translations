import copy,hashlib,json,re,shutil,subprocess
from pathlib import Path
import polib
base=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205');g=base/'GNOME-granskning';c=g/'genius/master/help';b=c/'batch-2026-12-06';tm=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-gnome.tmx')
R=lambda p:json.loads(p.read_text());W=lambda p,d:p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
rows=R(b/'row-review-part-32.json');assert len(rows)==25 and sum(x['changed'] for x in rows)==10
# Create cumulative diff and verify a clean reconstruction.
d=subprocess.run(['diff','-u','--label','a/genius.master.help.sv.original.po','--label','b/genius.master.help.sv.reviewed.po',str(c/'genius.master.help.sv.original.po'),str(c/'genius.master.help.sv.reviewed.po')],text=True,capture_output=True);assert d.returncode==1;(c/'genius.master.help.sv.review.diff').write_text(d.stdout)
work=b/'diff-check-work'
if work.exists():shutil.rmtree(work)
work.mkdir();shutil.copyfile(c/'genius.master.help.sv.original.po',work/'genius.master.help.sv.original.po')
patch=subprocess.run(['patch','--batch','-p1'],cwd=work,input=d.stdout,text=True,capture_output=True);assert patch.returncode==0,(patch.stdout,patch.stderr);assert (work/'genius.master.help.sv.original.po').read_bytes()==(c/'genius.master.help.sv.reviewed.po').read_bytes();shutil.rmtree(work)
# Record technical dictionary exceptions.
hun=c/'hunspell-undantag.md';txt=hun.read_text();add='\n- `OutputStyle`, `ResultsAsFloats`, `ScientificNotation`, `SlopefieldTicks`, `SumProductNumberOfTries`, `SumProductSFS`, `SumProductTolerance`, `SurfacePlotDrawLegends` — GEL-parameternamn; lämnas oförändrade.\n- `riktningsfältsdiagram`, `ytgrafer` — tekniska termer för plot-typer i Genius.\n'
if '`ResultsAsFloats`' not in txt:hun.write_text(txt.rstrip()+'\n'+add)
# Update validation results with exact TM state.
tmr=R(b/'tm-update-part-32.json');assert hashlib.sha256(tm.read_bytes()).hexdigest()==tmr['tmx_sha256']
v=R(b/'format-validation-part-32.json');manifest=R(b/'live-check-010/manifest.json')
v.update({'unified_diff_patch_dry_run':'passed','git_diff_check':'Passed for reviewed PO and report files. Unified diff patch-reconstruction verified; pre-existing blank whitespace lines are preserved.','component_gitleaks_findings':0,'tmx_gitleaks_findings':0,'tmx_xml_parse':'passed','tmx_total_units':tmr['tmx_total_units'],'tmx_unique_en_sv_pairs':tmr['tmx_unique_en_sv_pairs'],'tmx_sha256':tmr['tmx_sha256'],'tm_project_pairs_verified':tmr['tm_project_pairs_verified'],'tm_project_pairs_updated':tmr['tm_project_pairs_updated'],'tm_project_pairs_added':tmr['new_pairs_added'],'tmx_update_commit':None,'tmx_update_pushed_to_main':False,'tmx_update_remote_verified':False,'latest_live_snapshot_checked_utc':manifest.get('checked_at_utc',manifest.get('checked_at')),'submitted_to_damned_lies':False})
W(b/'format-validation-part-32.json',v)
part=copy.deepcopy(R(b/'report-part-31.json'));part['review_progress'].update({'user_facing_strings_reviewed':17,'translations_changed_this_batch':10,'user_facing_strings_left_unchanged':7,'code_examples_reviewed_and_left_unchanged':8,'rows_reviewed_cumulative':800,'rows_remaining':1666,'translations_changed_cumulative':360})
part['changed_entries']=[{'po_entry':r['po_entry'],'msgid':r['msgid'],'current':r['current'],'proposed':r['proposed']} for r in rows if r['changed']]
part['validation'].update({'local_po_statistics':v['local_po_statistics'],'l10n_lint':{'errors':v['l10n_lint_errors'],'warnings':v['l10n_lint_warnings'],'new_findings_vs_part_31':v['new_l10n_lint_findings_vs_part_31'],'removed_findings_vs_part_31':v['removed_l10n_lint_findings_vs_part_31'],'exit_status':v['l10n_lint_command_exit_status'],'gtk_used':False,'option':'--allow-translated-varnames','source_commit':'d3e49d786794c69896bd372a3f1a3d511c408f6e'},'protected_inline_values':'passed; DocBook markup and technical names preserved','hunspell':{'dictionary':'sv_SE','unknown_words':v['hunspell_unknown_words'],'documented_exceptions':v['hunspell_documented_exceptions']},'gitleaks':{'component':0,'tmx':0},'unified_diff_patch_dry_run':'passed','git_diff_check':v['git_diff_check']})
part['tm_update']=tmr;part['notes']=['Ingen inlämning till Damned Lies; Genius help är inte färdiggranskad.','Dagens verifierade POT/PO, aktivitetssida, upstream-master och genius.xml är oförändrade sedan live-check-010; kataloginventeringen hämtades inte om.','Batch 32 granskade posterna 776–800. Tio översättningar förbättrades; sju användarsynliga poster behölls och åtta GEL-ankare lämnades oförändrade.','Översättningsbara metavariabler lokaliserades; GEL-parameternamn, funktionsnamn och DocBook-taggar bevarades.','l10n-lint kördes utan --gtk med --allow-translated-varnames: 0 fel, 30 varningar, inga nya fynd och två borttagna informationsfynd jämfört med batch 31. Kommandot returnerar status 1 när varningar finns.','Hunspell-SV flaggade åtta GEL-parameternamn samt två tekniska termer; de finns i undantagslistan.','GNOME-TM kontrollerade 17 semantiska Genius-par, uppdaterade 10; åtta GEL-ankare exkluderades.','msgfmt --check körs först när hela katalogen är radgranskad.']
W(b/'report-part-32.json',part)
main=R(b/'report.json');orig=polib.pofile(str(c/'genius.master.help.sv.original.po'));new=polib.pofile(str(c/'genius.master.help.sv.reviewed.po'));om={(e.msgid,e.msgctxt):e for e in orig if not e.obsolete};assert om.keys()=={(e.msgid,e.msgctxt) for e in new if not e.obsolete}
changed=[{'po_entry':i,'msgid':e.msgid,'current':om[(e.msgid,e.msgctxt)].msgstr,'proposed':e.msgstr} for i,e in enumerate(new,1) if not e.obsolete and om[(e.msgid,e.msgctxt)].msgstr!=e.msgstr];assert len(changed)==360
main.update({'review_progress':part['review_progress'],'changed_entries':changed,'last_completed_batch':32,'last_batch_report':'report-part-32.json','batches':list(range(1,33)),'validation':part['validation'],'tm_update':tmr})
main['notes']=[x for x in main.get('notes',[]) if not x.startswith('Batch 32:')];main['notes'].append('Batch 32: posterna 776–800 granskades; 10 översättningar rättades, 7 användarsynliga poster behölls och 8 GEL-ankare lämnades oförändrade. Kumulativt 800/2466 poster granskade, 1666 återstår; 360 poster skiljer sig från originalfilen.')
W(b/'report.json',main)
readme=(c/'README.md').read_text()
readme=re.sub(r'Granskade \*\*\d[\d, ]* av 2 466\*\* katalogposter i följd; \*\*\d[\d, ]* återstår\*\*\. Batch \d+ omfattade.*?Kumulativt skiljer sig \*\*\d+ katalogposter\*\* från originalfilen.', 'Granskade **800 av 2 466** katalogposter i följd; **1 666 återstår**. Batch 32 omfattade posterna 776–800: 17 användarsynliga poster granskades (10 rättades, 7 behölls); 8 GEL-ankare lämnades oförändrade. Kumulativt skiljer sig **360 katalogposter** från originalfilen.', readme, count=1)
lines=readme.splitlines();clean=[];skip_report=False
for line in lines:
 if re.fullmatch(r'## Batch (?:28|29|30|31|32)',line):
  skip_report=True;continue
 if skip_report and line.startswith('- [Batchrapport]'):
  skip_report=False;continue
 skip_report=False
 if line.startswith('- Hunspell kördes'):
  line='- Hunspell kördes med systemets svenska `sv_SE`-ordlista på de nya formuleringarna. Alla rimliga undantag för matematiktermer, GEL-funktions- och parameternamn samt tekniska sammansättningar dokumenteras i [undantagslistan](hunspell-undantag.md). Batch 28 flaggade `wait`, `ChopTolerance` och `ContinuousNumberOfTries`; batch 29 åtta GEL-parameternamn; batch 30 åtta GEL-parameternamn och `heltalsutdata`; batch 31 åtta GEL-parameternamn och `högerrektangelreglerna`.'
 if line.startswith('- `l10n-lint --language sv`:'):
  line='- `l10n-lint --language sv --allow-translated-varnames`: 0 fel, 30 varningar. Batch 30 hade 0 nya och 0 borttagna fynd jämfört med batch 29; batch 31 hade 0 nya och 1 borttaget fynd jämfört med batch 30. `--gtk` användes inte.'
 if re.match(r'^Batch (?:28|29|30|31) verifierade ',line):
  continue
 clean.append(line)
sections=[]
for n,entries,changed,unchanged,anchors in [(32,'776–800',10,7,8),(31,'751–775',10,8,7),(30,'726–750',7,10,8),(29,'701–725',8,9,8),(28,'676–700',8,5,12)]:
 sections.append(f"## Batch {n}\n\n- [Batchrapport](batch-2026-12-06/report-part-{n}.json) · [aktivitet verifierad efter batch](batch-2026-12-06/activity-post-batch-{n}.json) · [radgranskning](batch-2026-12-06/row-review-part-{n}.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-{n}.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-{n}.json) · [validering](batch-2026-12-06/format-validation-part-{n}.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-{n}.json) · [Gitleaks](batch-2026-12-06/gitleaks-archive-part-{n}.json) · [Hunspell](batch-2026-12-06/hunspell-part-{n}-unknown.txt) · [baslinje](batch-2026-12-06/review-baseline-part-{n}.po)\n")
marker=next((i for i,line in enumerate(clean) if line=='## Batch 27'),None)
if marker is None:marker=next(i for i,line in enumerate(clean) if line.startswith('## Batch '))
clean[marker:marker]=sections
# Keep each recent TM update once, with exact remote commit hashes.
tm_entries=[
'Batch 28 verifierade 13 Genius-strängpar; 8 befintliga översättningar uppdaterades och 1 TM-post lades till. Tolv GEL-ankare, funktionsnamn och tekniska parametrar exkluderades. TMX: 309976 TU och 163545 unika EN–SV-par. Push verifierad på main: [fb314e5aefeb](https://github.com/yeager/swedish-tm/commit/fb314e5aefeb2a7d7a7d04afdc47119a2734c9dc). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-28.json).',
'Batch 29 verifierade 17 Genius-strängpar; 8 befintliga översättningar uppdaterades. Åtta GEL-ankare exkluderades. TMX: 309976 TU och 163545 unika EN–SV-par. Push verifierad på main: [e8e2eec4bbece6](https://github.com/yeager/swedish-tm/commit/e8e2eec4bbece6fbda0c75e351ff3439243523a5). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-29.json).',
'Batch 30 verifierade 17 Genius-strängpar; 7 befintliga översättningar uppdaterades. Åtta GEL-ankare exkluderades. TMX: 309976 TU och 163545 unika EN–SV-par. Push verifierad på main: [ddb5ffadd877](https://github.com/yeager/swedish-tm/commit/ddb5ffadd8773a39a3fc4e3fc61c450ef3b2c11e). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-30.json).',
'Batch 31 verifierade 18 Genius-strängpar; 10 befintliga översättningar uppdaterades. Sju GEL-ankare exkluderades. TMX: 309976 TU och 163545 unika EN–SV-par. Push verifierad på main: [19e3bf87d12c](https://github.com/yeager/swedish-tm/commit/19e3bf87d12c29a053a3e192a9c637c59c419f59). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-31.json).',
'Batch 32 verifierade 17 Genius-strängpar; 10 befintliga översättningar uppdaterades. Åtta GEL-ankare exkluderades. TMX: 309976 TU och 163545 unika EN–SV-par. Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-32.json).' ]
clean.extend(['',*tm_entries])
(c/'README.md').write_text('\n'.join(clean).rstrip()+'\n')
idx=R(g/'index.json')
for x in idx['reviews']:
 if x.get('path')=='genius/master/help':x.update({'reviewed_label':'arbetsfil · 800/2466 poster granskade','change_count':360,'entries_reviewed_this_pass':25,'entries_remaining_for_line_review':1666,'entries_reviewed_total':800,'latest_review_batch':32,'note':'Senaste POT/PO, upstream-master och genius.xml verifierades 2026-12-06; dagens live-check-010 gäller fortfarande. Batch 32: 25 poster granskade; 10 översättningar förbättrades, 7 användarsynliga poster behölls och 8 GEL-ankare lämnades oförändrade. Kumulativt 800/2466 poster granskade, 1666 återstår; 360 poster skiljer sig från originalfilen. Damned Lies visar 2465 översatta, 1 fuzzy och 0 oöversatta. Ingen inlämning eftersom radgranskningen inte är färdig.','tmx_sync_verified':True,'tmx_reviewed_pairs':529,'tmx_units_verified':tmr['tmx_total_units']})
W(g/'index.json',idx)
print(json.dumps({'progress':part['review_progress'],'tmx_sha256':tmr['tmx_sha256'],'diff_bytes':len(d.stdout)},ensure_ascii=False))
