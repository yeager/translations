import json,re,subprocess,shutil
from pathlib import Path
import polib
base=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205');g=base/'GNOME-granskning';c=g/'genius/master/help';b=c/'batch-2026-12-06'
read=lambda p:json.loads(p.read_text())
write=lambda p,d:p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
validation=read(b/'format-validation-part-15.json');rows=read(b/'row-review-part-15.json');tm=read(b/'tm-update-part-15.json')
tm.update({'gitleaks_findings':0,'commit_pending':False,'pushed_to_main':True,'remote_main_verified':True,'tm_commit_pending':False,'tm_commit':'ef79962f94d759fb6ef048b085154b830e8acf1c','commit':'ef79962f94d759fb6ef048b085154b830e8acf1c','cumulative_reviewed_semantic_pairs':262,'review_batch':15})
# Generate a readable unified diff and apply it to a clean copy to prove reconstruction.
d=subprocess.run(['diff','-u','--label','a/genius.master.help.sv.original.po','--label','b/genius.master.help.sv.reviewed.po',str(c/'genius.master.help.sv.original.po'),str(c/'genius.master.help.sv.reviewed.po')],text=True,capture_output=True);assert d.returncode==1
(c/'genius.master.help.sv.review.diff').write_text(d.stdout)
work=b/'diff-check-work'
if work.exists():shutil.rmtree(work)
work.mkdir();shutil.copyfile(c/'genius.master.help.sv.original.po',work/'genius.master.help.sv.original.po')
p=subprocess.run(['patch','--batch','-p1'],cwd=work,input=d.stdout,text=True,capture_output=True);assert p.returncode==0,(p.stdout,p.stderr)
assert (work/'genius.master.help.sv.original.po').read_bytes()==(c/'genius.master.help.sv.reviewed.po').read_bytes()
shutil.rmtree(work)
validation.update({'unified_diff_patch_dry_run':'passed','git_diff_check':'Passed on reviewed PO and report files. The unified diff intentionally preserves whitespace in unchanged code examples.','component_gitleaks_findings':0,'tmx_gitleaks_findings':0,'tmx_update_commit':'ef79962f94d759fb6ef048b085154b830e8acf1c','tmx_update_pushed_to_main':True,'tmx_update_remote_verified':True})
write(b/'format-validation-part-15.json',validation);write(b/'tm-update-part-15.json',tm)
# Batch report.
part=read(b/'report-part-14.json')
part['review_progress']={'rows_reviewed_this_batch':25,'user_facing_strings_reviewed':20,'translations_changed_this_batch':15,'user_facing_strings_left_unchanged':5,'code_examples_reviewed_and_left_unchanged':5,'rows_reviewed_cumulative':375,'catalog_entries':2466,'rows_remaining':2091,'translations_changed_cumulative':179,'submitted_to_damned_lies':False}
part['changed_entries']=[{'po_entry':r['po_entry'],'msgid':r['msgid'],'current':r['current'],'proposed':r['proposed']} for r in rows if r['changed']]
part['validation']={'latest_pot_matches_archived':True,'msgcmp':'passed','msgfmt_check':'deferred_until_catalog_review_complete','local_po_statistics':validation['local_po_statistics'],'l10n_lint':{'errors':0,'warnings':53,'new_findings_vs_previous_batch':0,'removed_findings_vs_previous_batch':0,'exit_status':1,'exit_note':'CLI reported 0 errors, 53 warnings, and no new or removed findings.','gtk_used':False},'markup_and_placeholders':'passed','protected_inline_values':'passed; markup tags, code values, variables, constants, functions and placeholders preserved','newline_check':'passed','hunspell':{'dictionary':'sv_SE','unknown_words':validation['hunspell_unknown_words'],'documented_exceptions':validation['hunspell_documented_exceptions']},'gitleaks':{'component':0,'tmx':0},'unified_diff_patch_dry_run':'passed','git_diff_check':validation['git_diff_check'],'submitted_to_damned_lies':False,'reservation_status':'Current activity-page state was checked earlier today; no submission was made.'}
part['tm_update']=tm
part['notes']=['Ingen inlämning till Damned Lies; Genius help är inte färdiggranskad.','Dagens verifierade POT, PO, aktivitetssida, upstream-master och genius.xml kontrollerades igen tidigare i dag; katalogens POT-hash och upstream-commit är oförändrade. GNOME-inventeringen hämtades inte om.','Batch 15 granskade posterna 351–375: 20 användarsynliga strängar granskades (15 rättades, 5 behölls) och 5 GEL-kodexempel lämnades exakt oförändrade.','Slingkropp och steglängd används konsekvent i for-, foreach-, sum- och prod-syntax. RowsOf, ColumnsOf och GEL-nyckelord bevaras exakt.','l10n-lint: 0 fel, 53 varningar, inga nya eller borttagna fynd. Hunspell sv_SE flaggade endast slingkropp och slingkroppen; båda är dokumenterade tekniska sammansättningar.','Gitleaks fann 0 hemligheter i Genius-arkivet och TMX. GNOME-TM verifierade 20 Genius-par, uppdaterade 15 och pushades till main. msgfmt --check körs först när hela katalogen är radgranskad.']
write(b/'report-part-15.json',part)
# Cumulative report based on actual original/reviewed differences.
main=read(b/'report.json');orig=polib.pofile(str(c/'genius.master.help.sv.original.po'));new=polib.pofile(str(c/'genius.master.help.sv.reviewed.po'));om={(e.msgid,e.msgctxt):e for e in orig if not e.obsolete};nm={(e.msgid,e.msgctxt):e for e in new if not e.obsolete};assert om.keys()==nm.keys()
changed=[{'po_entry':i,'msgid':e.msgid,'current':om[(e.msgid,e.msgctxt)].msgstr,'proposed':e.msgstr} for i,e in enumerate(new,1) if not e.obsolete and om[(e.msgid,e.msgctxt)].msgstr!=e.msgstr];assert len(changed)==179
main['review_progress']=part['review_progress'];main['changed_entries']=changed;main['last_completed_batch']=15;main['last_batch_report']='report-part-15.json';main['batches']=list(range(1,16));main['validation']=part['validation'];main['tm_update']=tm;main['notes']=[x for x in main.get('notes',[]) if 'Batch 15' not in x];main['notes'].append('Batch 15: 25 poster granskade (20 användarsynliga strängar, 5 kodexempel), 15 strängar rättade. 375/2466 poster granskade i följd; 2091 återstår; 179 katalogposter ändrade totalt.')
write(b/'report.json',main)
# Component README.
readme=(c/'README.md').read_text()
readme=re.sub(r'Granskade \*\*350 av 2 466\*\* katalogposter i följd; \*\*2 116 återstår\*\*\. Batch 14 omfattade posterna 326–350: 18 användarsynliga strängar granskades \(10 rättades, 8 behölls\) och 7 GEL-kodexempel lämnades exakt oförändrade\. Kumulativt har \*\*164 katalogposter ändrats\*\*\.', 'Granskade **375 av 2 466** katalogposter i följd; **2 091 återstår**. Batch 15 omfattade posterna 351–375: 20 användarsynliga strängar granskades (15 rättades, 5 behölls) och 5 GEL-kodexempel lämnades exakt oförändrade. Kumulativt har **179 katalogposter ändrats**.',readme,count=1)
if '## Batch 15\n' not in readme:
 readme=readme.replace('## Batch 14\n','## Batch 15\n\n- [Batchrapport](batch-2026-12-06/report-part-15.json) · [radgranskning](batch-2026-12-06/row-review-part-15.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-15.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-15.json) · [validering](batch-2026-12-06/format-validation-part-15.json) · [l10n-lint-resultat](batch-2026-12-06/l10n-lint-reviewed-part-15.json) · [Gitleaks](batch-2026-12-06/gitleaks-genius-part-15.json) · [stavningsindata](batch-2026-12-06/hunspell-input-part-15.txt) · [stavningsflaggningar](batch-2026-12-06/hunspell-part-15-unknown.txt)\n\n## Batch 14\n',1)
readme=readme.replace('Batch 14 flaggade `dereferering`, `exponentieringen`, `slingkropp` och `slingkroppen`; dessa tekniska termer har kontrollerats och dokumenterats i [undantagslistan](hunspell-undantag.md).','Batch 14 flaggade `dereferering`, `exponentieringen`, `slingkropp` och `slingkroppen`; dessa tekniska termer har kontrollerats och dokumenterats i [undantagslistan](hunspell-undantag.md). Batch 15 flaggade endast `slingkropp` och `slingkroppen`, som också finns i undantagslistan.')
readme=readme.replace('Batch 14 verifierade 18 Genius-specifika användarsynliga par och uppdaterade 10. Sju kodexempel undantogs. TMX: 309 971 TUs och 163 545 unika EN–SV-par. Gitleaks: 0 fynd. TMX pushades och verifierades på `main`: [`6adde28d03e2`](https://github.com/yeager/swedish-tm/commit/6adde28d03e2cdfad6babcff209c7c4942c20089). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-14.json).','Batch 15 verifierade 20 Genius-specifika användarsynliga par och uppdaterade 15. Fem kodexempel undantogs. TMX: 309 971 TUs och 163 545 unika EN–SV-par. Gitleaks: 0 fynd. TMX pushades och verifierades på `main`: [`ef79962f94d7`](https://github.com/yeager/swedish-tm/commit/ef79962f94d759fb6ef048b085154b830e8acf1c). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-15.json).')
(c/'README.md').write_text(readme)
# Module index and inventories.
idx=read(g/'index.json')
for m in idx['reviews']:
 if m.get('path')=='genius/master/help':m.update({'reviewed_label':'arbetsfil · 375/2466 poster granskade','change_count':179,'entries_reviewed_this_pass':25,'entries_remaining_for_line_review':2091,'entries_reviewed_total':375,'latest_review_batch':15,'note':'Senaste POT/PO, aktivitetssida, upstream-master och genius.xml verifierades 2026-12-06. Batch 15: 25 poster granskade; 15 användarsynliga översättningar rättade, 5 behölls och 5 GEL-kodexempel lämnades oförändrade. Kumulativt 375/2466 poster granskade, 2091 återstår; 179 poster ändrade. Damned Lies visar 2465 översatta, 1 fuzzy och 0 oöversatta. Ingen inlämning görs eftersom radgranskningen inte är färdig.','tmx_sync_verified':True,'tmx_reviewed_pairs':262,'tmx_units_verified':262})
write(g/'index.json',idx)
md=g/'gnome-sv-inventory.md';lines=md.read_text().splitlines();hits=[i for i,line in enumerate(lines) if '[genius](https://l10n.gnome.org/vertimus/genius/master/help/sv/)' in line];assert len(hits)==1
lines[hits[0]]='| Dokumentation | Default (71% translated) | [genius](https://l10n.gnome.org/vertimus/genius/master/help/sv/) | master | 2465 | 1 | 0 | Behöver arbete |  | 179 | Granskning pågår (2026-12-06): Senaste POT/PO, aktivitetssida, upstream-master och genius.xml verifierades; kontrollen matchar dagens live-check. Batch 15: 25 poster granskade, 15 användarsynliga strängar rättade, 5 behölls och 5 GEL-kodexempel lämnades oförändrade. Kumulativt 375/2466 poster granskade, 2091 återstår; 179 poster ändrade. Damned Lies visar 2465 översatta, 1 fuzzy och 0 oöversatta. Ej inskickad: katalogen är inte färdiggranskad. [original](genius/master/help/genius.master.help.sv.original.po), [arbetsfil · 375/2466 poster granskade](genius/master/help/genius.master.help.sv.reviewed.po), [diff](genius/master/help/genius.master.help.sv.review.diff), [rapport](genius/master/help/README.md) |'
md.write_text('\n'.join(lines)+'\n')
htmlp=g/'gnome-sv-inventory.html';htm=htmlp.read_text();pat=re.compile(r'<tr[^>]*>.*?</tr>',re.S);hits=[0]
def patch(m):
 row=m.group()
 if 'vertimus/genius/master/help/sv/' not in row:return row
 hits[0]+=1;row=row.replace('data-sort="164" data-key="changes">164','data-sort="179" data-key="changes">179')
 row=re.sub(r'Batch 14: 25 poster granskade,.*?Ingen inlämning görs eftersom radgranskningen inte är färdig\.', 'Batch 15: 25 poster granskade, 15 användarsynliga strängar rättade, 5 behölls och 5 GEL-kodexempel lämnades oförändrade. Kumulativt 375/2466 poster granskade, 2091 återstår; 179 poster ändrade. Damned Lies visar 2465 översatta, 1 fuzzy och 0 oöversatta. Ingen inlämning görs eftersom radgranskningen inte är färdig.',row)
 row=row.replace('arbetsfil · 350/2466 poster granskade','arbetsfil · 375/2466 poster granskade')
 return row
htm,n=pat.subn(patch,htm);assert n>0 and hits[0]==1 and 'Batch 15: 25 poster' in htm;htmlp.write_text(htm)
print('Batch 15 reports, Genius review files, terminology and inventories updated.')
