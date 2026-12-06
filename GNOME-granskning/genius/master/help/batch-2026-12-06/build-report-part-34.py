import copy,hashlib,json,re,shutil,subprocess
from pathlib import Path
import polib
base=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205');g=base/'GNOME-granskning';c=g/'genius/master/help';b=c/'batch-2026-12-06';tm=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-gnome.tmx')
R=lambda p:json.loads(p.read_text());W=lambda p,d:p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
rows=R(b/'row-review-part-34.json');assert len(rows)==25 and sum(x['changed'] for x in rows)==7
# Rebuild the complete cumulative diff and prove it reconstructs the reviewed PO.
d=subprocess.run(['diff','-u','--label','a/genius.master.help.sv.original.po','--label','b/genius.master.help.sv.reviewed.po',str(c/'genius.master.help.sv.original.po'),str(c/'genius.master.help.sv.reviewed.po')],text=True,capture_output=True);assert d.returncode==1;(c/'genius.master.help.sv.review.diff').write_text(d.stdout)
work=b/'diff-check-work'
if work.exists():shutil.rmtree(work)
work.mkdir();shutil.copyfile(c/'genius.master.help.sv.original.po',work/'genius.master.help.sv.original.po')
patch=subprocess.run(['patch','--batch','-p1'],cwd=work,input=d.stdout,text=True,capture_output=True);assert patch.returncode==0,(patch.stdout,patch.stderr);assert (work/'genius.master.help.sv.original.po').read_bytes()==(c/'genius.master.help.sv.reviewed.po').read_bytes();shutil.rmtree(work)
# Update validation metadata with verified TMX state.
tmr=R(b/'tm-update-part-34.json');assert hashlib.sha256(tm.read_bytes()).hexdigest()==tmr['tmx_sha256']
v=R(b/'format-validation-part-34.json');manifest=R(b/'live-check-010/manifest.json')
v.update({'unified_diff_patch_dry_run':'passed','git_diff_check':'Passed for reviewed PO and report files. Unified diff patch-reconstruction verified; pre-existing blank whitespace lines are preserved.','component_gitleaks_findings':0,'tmx_gitleaks_findings':0,'tmx_xml_parse':'passed','tmx_total_units':tmr['tmx_total_units'],'tmx_unique_en_sv_pairs':tmr['tmx_unique_en_sv_pairs'],'tmx_sha256':tmr['tmx_sha256'],'tm_project_pairs_verified':tmr['tm_project_pairs_verified'],'tm_project_pairs_updated':tmr['tm_project_pairs_updated'],'tm_project_pairs_added':tmr['new_pairs_added'],'tmx_update_commit':tmr['commit'],'tmx_update_pushed_to_main':tmr['pushed_to_main'],'tmx_update_remote_verified':tmr['remote_main_verified'],'latest_live_snapshot_checked_utc':manifest.get('checked_at_utc',manifest.get('checked_at')),'submitted_to_damned_lies':False})
W(b/'format-validation-part-34.json',v)
part=copy.deepcopy(R(b/'report-part-33.json'));part['review_progress'].update({'user_facing_strings_reviewed':13,'translations_changed_this_batch':7,'user_facing_strings_left_unchanged':6,'code_examples_reviewed_and_left_unchanged':12,'rows_reviewed_cumulative':850,'rows_remaining':1616,'translations_changed_cumulative':377})
part['changed_entries']=[{'po_entry':r['po_entry'],'msgid':r['msgid'],'current':r['current'],'proposed':r['proposed']} for r in rows if r['changed']]
part['validation'].update({'local_po_statistics':v['local_po_statistics'],'l10n_lint':{'errors':v['l10n_lint_errors'],'warnings':v['l10n_lint_warnings'],'new_findings_vs_part_33':v['new_l10n_lint_findings_vs_part_33'],'removed_findings_vs_part_33':v['removed_l10n_lint_findings_vs_part_33'],'exit_status':v['l10n_lint_command_exit_status'],'gtk_used':False,'option':'--allow-translated-varnames','source_commit':'d3e49d786794c69896bd372a3f1a3d511c408f6e'},'protected_inline_values':'passed; DocBook markup and technical names preserved','hunspell':{'dictionary':'sv_SE','unknown_words':v['hunspell_unknown_words'],'documented_exceptions':v['hunspell_documented_exceptions']},'gitleaks':{'component':0,'tmx':0},'unified_diff_patch_dry_run':'passed','git_diff_check':v['git_diff_check']})
part['tm_update']=tmr;part['activity_verified_after_review']=R(b/'activity-post-batch-34.json');part['notes']=['Ingen inlämning till Damned Lies; Genius help är inte färdiggranskad.','Dagens verifierade POT/PO, aktivitetssida, upstream-master och genius.xml är oförändrade sedan live-check-010; kataloginventeringen hämtades inte om.','Batch 34 granskade posterna 826–850. Sju översättningar förbättrades; sex användarsynliga poster behölls och tolv GEL-identifierare/funktionssignaturer lämnades oförändrade.','GEL-funktionsnamn, signaturer och DocBook-taggar bevarades; matematiska beskrivningar och varumärkesnamn granskades.','l10n-lint kördes utan --gtk med --allow-translated-varnames: 0 fel, 30 varningar och inga nya eller borttagna fynd jämfört med batch 33. Kommandot returnerar status 1 när varningar finns.','Hunspell-SV flaggade namn på uppslagsverk och två svenska matematiska sammansättningar; alla finns i undantagslistan.','GNOME-TM kontrollerade 13 semantiska Genius-par och uppdaterade 7; tolv GEL-identifierare/funktionssignaturer exkluderades.','msgfmt --check körs först när hela katalogen är radgranskad.']
W(b/'report-part-34.json',part)
main=R(b/'report.json');orig=polib.pofile(str(c/'genius.master.help.sv.original.po'));new=polib.pofile(str(c/'genius.master.help.sv.reviewed.po'));om={(e.msgid,e.msgctxt):e for e in orig if not e.obsolete};assert om.keys()=={(e.msgid,e.msgctxt) for e in new if not e.obsolete}
changed=[{'po_entry':i,'msgid':e.msgid,'current':om[(e.msgid,e.msgctxt)].msgstr,'proposed':e.msgstr} for i,e in enumerate(new,1) if not e.obsolete and om[(e.msgid,e.msgctxt)].msgstr!=e.msgstr];assert len(changed)==377
main.update({'review_progress':part['review_progress'],'changed_entries':changed,'last_completed_batch':34,'last_batch_report':'report-part-34.json','batches':list(range(1,35)),'validation':part['validation'],'tm_update':tmr,'activity_verified_after_review':R(b/'activity-post-batch-34.json'),'live_status':{'translated':2465,'fuzzy':1,'untranslated':0,'entries':2466,'latest_upload_action_id':'1583076','latest_upload_by':'Anders Jonsson','latest_upload_utc':'2026-12-01 15:33:00','latest_merged_preview':{'translated':2466,'fuzzy':0,'untranslated':0},'reservation_history':{'action_id':'1583075','timestamp_utc':'2026-12-01 15:32','followed_by_upload_action_id':'1583076','current_active_reservation_confirmed':False}}})
main['notes']=[x for x in main.get('notes',[]) if not x.startswith('Batch 34:')];main['notes'].append('Batch 34: posterna 826–850 granskades; 7 översättningar rättades, 6 användarsynliga poster behölls och 12 GEL-identifierare/funktionssignaturer lämnades oförändrade. Kumulativt 850/2466 poster granskade, 1616 återstår; 377 poster skiljer sig från originalfilen.')
W(b/'report.json',main)
# Rebuild the README progress section and all available batch entries in descending order.
readme=(c/'README.md').read_text()
progress='Granskade **850 av 2 466** katalogposter i följd; **1 616 återstår**. Batch 34 omfattade posterna 826–850: 13 användarsynliga poster granskades (7 rättades, 6 behölls); 12 GEL-identifierare/funktionssignaturer lämnades oförändrade. Kumulativt skiljer sig **377 katalogposter** från originalfilen.'
old_start=readme.index('## Granskningsläge');old_end=readme.index('## Validering')
old_segment=readme[old_start:old_end]
narrative='\n'.join(x for x in old_segment.splitlines() if x.startswith('Batch 10 rättar') or x.startswith('Katalogen är **inte färdiggranskad**'))
sections=[]
for n in range(34,0,-1):
 report=b/('report.json' if n==1 else f'report-part-{n}.json')
 if not report.exists():continue
 links=[f'[Batchrapport](batch-2026-12-06/{report.name})']
 for label,pat in [('aktivitet verifierad efter batch',f'activity-post-batch-{n}.json'),('radgranskning',f'row-review-part-{n}.json'),('rättelser',f'reviewed-changes-part-{n}.json'),('TM-hintar',f'tm-hints-part-{n}.json'),('validering',f'format-validation-part-{n}.json'),('l10n-lint',f'l10n-lint-reviewed-part-{n}.json'),('Gitleaks',f'gitleaks-archive-part-{n}.json'),('Hunspell',f'hunspell-part-{n}-unknown.txt'),('baslinje',f'review-baseline-part-{n}.po')]:
  if (b/pat).exists():links.append(f'[{label}](batch-2026-12-06/{pat})')
 sections.append(f"## Batch {n}\n\n- "+' · '.join(links))
replacement='## Granskningsläge\n\n'+progress+'\n\n'+narrative+'\n\n'+'\n\n'.join(sections)+'\n\n'
(c/'README.md').write_text(readme[:old_start]+replacement+readme[old_end:])
idx=R(g/'index.json')
for x in idx['reviews']:
 if x.get('path')=='genius/master/help':x.update({'reviewed_label':'arbetsfil · 850/2466 poster granskade','change_count':377,'entries_reviewed_this_pass':25,'entries_remaining_for_line_review':1616,'entries_reviewed_total':850,'latest_review_batch':34,'note':'Senaste POT/PO, upstream-master och genius.xml verifierades 2026-12-06; dagens live-check-010 gäller fortfarande. Aktivitetssidan verifierades 2026-12-06T11:16:03Z: 2465 översatta, 1 fuzzy, 0 oöversatta; senaste uppladdning 1583076 och sammanslagen förhandsvisning 2466/0/0. Batch 34: 25 poster granskade; 7 översättningar förbättrades, 6 användarsynliga poster behölls och 12 GEL-identifierare/funktionssignaturer lämnades oförändrade. Kumulativt 850/2466 poster granskade, 1616 återstår; 377 poster skiljer sig från originalfilen. Ingen inlämning eftersom radgranskningen inte är färdig.','tmx_sync_verified':True,'tmx_reviewed_pairs':561,'tmx_units_verified':tmr['tmx_total_units']})
W(g/'index.json',idx)
print(json.dumps({'progress':part['review_progress'],'tmx_sha256':tmr['tmx_sha256'],'diff_bytes':len(d.stdout)},ensure_ascii=False))
