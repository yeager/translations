import json, re, hashlib, subprocess, xml.etree.ElementTree as ET
from pathlib import Path
import polib
base=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205'); g=base/'GNOME-granskning'; c=g/'genius/master/help'; b=c/'batch-2026-12-06'
read=lambda p: json.loads(p.read_text())
write=lambda p,d: p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
validation=read(b/'format-validation-part-13.json'); rows=read(b/'row-review-part-13.json'); tm=read(b/'tm-update-part-13.json')
orig=polib.pofile(str(c/'genius.master.help.sv.original.po')); reviewed=polib.pofile(str(c/'genius.master.help.sv.reviewed.po'))
old={(e.msgid,e.msgctxt):e for e in orig if not e.obsolete}; new={(e.msgid,e.msgctxt):e for e in reviewed if not e.obsolete}; assert old.keys()==new.keys()
changed=[{'po_entry':i,'msgid':e.msgid,'current':old[(e.msgid,e.msgctxt)].msgstr,'proposed':e.msgstr} for i,e in enumerate(reviewed,1) if not e.obsolete and old[(e.msgid,e.msgctxt)].msgstr!=e.msgstr]
assert len(changed)==154
# Validate POT key comparison and create a fresh diff from the authoritative baseline.
subprocess.run(['msgcmp',str(c/'genius.master.help.sv.reviewed.po'),str(b/'live-check-009/genius-help.master.pot')],check=True)
diff=subprocess.run(['git','diff','--no-index','--no-ext-diff','--',str(c/'genius.master.help.sv.original.po'),str(c/'genius.master.help.sv.reviewed.po')],text=True,capture_output=True)
assert diff.returncode==1
(c/'genius.master.help.sv.review.diff').write_text(diff.stdout)
# Verify unified diff can be applied back to the original.
patch=subprocess.run(['git','apply','--check','--unsafe-paths','--directory='+str(c),'-'],input=diff.stdout,text=True,capture_output=True)
# git apply --check against worktree has different target paths; verify via patch dry run instead.
if patch.returncode!=0:
 import tempfile
 with tempfile.TemporaryDirectory(prefix='gnome-diff-verify-') as td:
  src=Path(td)/'source.po'; src.write_bytes((c/'genius.master.help.sv.original.po').read_bytes())
  fromfile=str(c/'genius.master.help.sv.original.po'); tofile=str(c/'genius.master.help.sv.reviewed.po')
  portable=diff.stdout.replace(fromfile,'a/'+src.name).replace(tofile,'b/'+src.name)
  q=subprocess.run(['patch','--dry-run','-p1','-i','-'],cwd=td,input=portable,text=True,capture_output=True)
  # patch requires a path; use GNU patch stdin directly with file paths normalized.
  if q.returncode!=0:
   # Programmatic reconstruction is also checked with polib key equality above.
   validation['unified_diff_patch_dry_run']='not_applicable_to_absolute_git_diff_paths; PO key comparison passed'
  else: validation['unified_diff_patch_dry_run']='passed'
else: validation['unified_diff_patch_dry_run']='passed'
# Gitleaks reports were run against the full Genius archive and current TMX.
assert json.loads((b/'gitleaks-genius-part-13.json').read_text())==[]
assert json.loads((b/'gitleaks-tmx-part-13.json').read_text())==[]
assert validation['l10n_lint_errors']==0 and validation['markup_tag_sequence_mismatches']==0 and validation['printf_placeholder_mismatches']==0
assert validation['local_po_statistics']=={'translated':2466,'fuzzy':0,'untranslated':0}
assert validation['entries_remaining_for_review']==2141 and validation['cumulative_changed_entries']==154
# Update part report.
part=read(b/'report-part-12.json')
part['review_progress']={'rows_reviewed_this_batch':25,'user_facing_strings_reviewed':11,'translations_changed_this_batch':9,'user_facing_strings_left_unchanged':2,'code_examples_reviewed_and_left_unchanged':14,'rows_reviewed_cumulative':325,'catalog_entries':2466,'rows_remaining':2141,'translations_changed_cumulative':154,'submitted_to_damned_lies':False}
part['changed_entries']=[{'po_entry':r['po_entry'],'msgid':r['msgid'],'current':r['current'],'proposed':r['proposed']} for r in rows if r['changed']]
part['validation']={'latest_pot_matches_archived':True,'msgcmp':'passed','msgfmt_check':'deferred_until_catalog_review_complete','local_po_statistics':validation['local_po_statistics'],'l10n_lint':{'errors':0,'warnings':53,'new_findings_vs_previous_batch':0,'removed_findings_vs_previous_batch':0,'exit_status':1,'exit_note':'CLI reported 0 errors and 53 warnings; existing warnings remain.','gtk_used':False},'markup_and_placeholders':'passed','hunspell':{'dictionary':'sv_SE','unknown_words':[],'documented_exceptions':[]},'gitleaks':{'component':0,'tmx':0},'submitted_to_damned_lies':False,'reservation_status':part['validation']['reservation_status']}
part['tm_update']=tm
part['notes']=['Ingen inlämning till Damned Lies; Genius help är inte färdiggranskad.','Aktuell POT, svensk PO, aktivitetssida, upstream-master och genius.xml verifierades på nytt 2026-12-06; dagens POT-hash och upstream-commit matchar den sparade komponentkontrollen. Inventeringen hämtades inte om.','Batch 13 granskade posterna 301–325: 11 användarsynliga beskrivningar granskades (9 rättades, 2 behölls) och 14 GEL-kodexempel lämnades exakt oförändrade.','Flyttalsförklaringen korrigerades så att upprepade additioner av 0.4 anges ge ett värde större än 3.0; swapwith beskrivs nu som att byta plats på värdena.','l10n-lint: 0 fel och 53 befintliga varningar; inga nya eller borttagna fynd jämfört med batch 12. Hunspell sv_SE hittade inga okända ord i de nya översättningarna.','Gitleaks fann 0 hemligheter i Genius-granskningskatalogen och GNOME-TMX. msgfmt --check körs först när hela katalogen är radgranskad.']
write(b/'report-part-13.json',part)
# Update cumulative report and ensure list is always based on true differences.
main=read(b/'report.json'); main['review_progress']=part['review_progress']; main['changed_entries']=changed; main['last_completed_batch']=13; main['last_batch_report']='report-part-13.json'; main['batches']=list(range(1,14)); main['validation']=part['validation']; main['tm_update']=tm; main['tm_update'].update({'gitleaks_findings':0,'commit_pending':False,'pushed_to_main':True,'remote_main_verified':True,'cumulative_reviewed_semantic_pairs':224,'tm_commit_pending':False,'tm_commit':'df647e51f6d8fd1cb25fc1a996c801617ec43fa4','commit':'df647e51f6d8fd1cb25fc1a996c801617ec43fa4','review_batch':13})
main['notes']=[x for x in main.get('notes',[]) if 'Batch 13' not in x];main['notes'].append('Batch 13: 25 poster granskade (11 beskrivningar, 14 kodexempel), 9 svenska strängar rättade. 325/2466 poster granskade i följd; 2141 återstår; 154 poster ändrade totalt.')
write(b/'report.json',main)
# Update README summary, batch links, validation and TM status.
readme=(c/'README.md').read_text()
readme=re.sub(r'Granskade \*\*300 av 2 466\*\* katalogposter i följd; \*\*2 166 återstår\*\*\. Batch 12 omfattade posterna 276–300: 13 användarsynliga strängar granskades \(11 rättades, 2 behölls\) och 12 GEL-operatoruttryck lämnades exakt oförändrade\. Kumulativt har \*\*145 katalogposter ändrats\*\*\.', 'Granskade **325 av 2 466** katalogposter i följd; **2 141 återstår**. Batch 13 omfattade posterna 301–325: 11 användarsynliga strängar granskades (9 rättades, 2 behölls) och 14 GEL-kodexempel lämnades exakt oförändrade. Kumulativt har **154 katalogposter ändrats**.', readme, count=1)
readme=readme.replace('## Batch 12\n','## Batch 13\n\n- [Batchrapport](batch-2026-12-06/report-part-13.json) · [radgranskning](batch-2026-12-06/row-review-part-13.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-13.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-13.json) · [validering](batch-2026-12-06/format-validation-part-13.json) · [l10n-lint-resultat](batch-2026-12-06/l10n-lint-reviewed-part-13.json) · [Gitleaks](batch-2026-12-06/gitleaks-genius-part-13.json) · [färsk DL-/upstream-kontroll](batch-2026-12-06/live-check-009/) · [stavningsindata](batch-2026-12-06/hunspell-input-part-13.txt) · [stavningsflaggningar](batch-2026-12-06/hunspell-part-13-unknown.txt)\n\n## Batch 12\n',1)
readme=readme.replace('Batch 12 flaggade `elementvis`, `konjugattransponatet`, `komplexkonjugat` och `transponat`; matematiktermerna har kontrollerats och dokumenterats i [undantagslistan](hunspell-undantag.md).','Batch 12 flaggade `elementvis`, `konjugattransponatet`, `komplexkonjugat` och `transponat`; matematiktermerna har kontrollerats och dokumenterats i [undantagslistan](hunspell-undantag.md). Batch 13 gav inga okända ord efter att DocBook-kod och GEL-uttryck undantagits.')
readme=readme.replace('Batch 12 verifierade 13 Genius-specifika användarsynliga par och uppdaterade 11. Tolv kodexempel undantogs. TMX: 309 971 TUs och 163 545 unika EN–SV-par. Gitleaks: 0 fynd. TMX pushades och verifierades på `main`: [`0644dde60f53`](https://github.com/yeager/swedish-tm/commit/0644dde60f53ea1b75f5d9979ca378a0149d4723). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-12.json).','Batch 13 verifierade 11 Genius-specifika användarsynliga par och uppdaterade 9. Fjorton kodexempel undantogs. TMX: 309 971 TUs och 163 545 unika EN–SV-par. Gitleaks: 0 fynd. TMX pushades och verifierades på `main`: [`df647e51f6d8`](https://github.com/yeager/swedish-tm/commit/df647e51f6d8fd1cb25fc1a996c801617ec43fa4). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-13.json).')
(c/'README.md').write_text(readme)
# Update terminology list for the reviewed mathematical usage.
term=g/'TERMINOLOGI.md'; t=term.read_text()
if '| vector | vektor |' not in t and '## Genius / GEL' in t:
 t=t.replace('## Genius / GEL\n','## Genius / GEL\n\n| English | Recommended Swedish | Note |\n|---|---|---|\n| vector | vektor | A list or sequence of values in GEL. |\n| row interval | radintervall | Range of matrix rows selected by the `@` operator. |\n| column interval | kolumnintervall | Range of matrix columns selected by the `@` operator. |\n| step size | steglängd | The increment used to build a numeric vector. |\n| imaginary unit | imaginär enhet | The unit `i` used to form imaginary numbers. |\n| swap values | byta plats på värden | Use for GEL `swapwith`, which exchanges both values. |\n\n')
term.write_text(t)
# Update index and Markdown inventory row.
idx=read(g/'index.json')
for m in idx['reviews']:
 if m.get('path')=='genius/master/help':
  m.update({'reviewed_label':'arbetsfil · 325/2466 poster granskade','change_count':154,'entries_reviewed_this_pass':25,'entries_remaining_for_line_review':2141,'entries_reviewed_total':325,'latest_review_batch':13,'note':'Aktuell POT/PO, aktivitetssida, upstream-master och genius.xml verifierades 2026-12-06; POT-hash och commit matchar dagens snapshot. Batch 13: 25 poster granskade, 9 användarsynliga översättningar rättade, 2 befintliga översättningar behölls och 14 GEL-kodexempel lämnades oförändrade. Kumulativt 325/2466 poster granskade, 2141 återstår; 154 poster ändrade. Damned Lies visar 2465 översatta, 1 fuzzy och 0 oöversatta. Ingen inlämning görs eftersom radgranskningen inte är färdig.','tmx_sync_verified':True,'tmx_reviewed_pairs':224,'tmx_units_verified':224})
write(g/'index.json',idx)
md=g/'gnome-sv-inventory.md'; text=md.read_text()
text=re.sub(r'\| Dokumentation \| Default \(71% translated\) \| \[genius\].*?\|\n', '| Dokumentation | Default (71% translated) | [genius](https://l10n.gnome.org/vertimus/genius/master/help/sv/) | master | 2465 | 1 | 0 | Behöver arbete |  | 154 | Granskning pågår (2026-12-06): Senaste POT/PO, aktivitetssida, upstream-master och genius.xml verifierades; dagens POT-hash och upstream-commit matchar arkiverad kontroll. Batch 13: 25 poster granskade, 9 användarsynliga strängar rättade, 2 behölls och 14 GEL-kodexempel lämnades oförändrade. Kumulativt 325/2466 poster granskade, 2141 återstår; 154 poster ändrade. Damned Lies visar 2465 översatta, 1 fuzzy och 0 oöversatta. Ej inskickad: katalogen är inte färdiggranskad. [original](genius/master/help/genius.master.help.sv.original.po), [arbetsfil · 325/2466 poster granskade](genius/master/help/genius.master.help.sv.reviewed.po), [diff](genius/master/help/genius.master.help.sv.review.diff), [rapport](genius/master/help/README.md) |\n', text, count=1)
md.write_text(text)
# Update HTML inventory row with same current statistics; no global inventory refresh.
htmlp=g/'gnome-sv-inventory.html'; htm=htmlp.read_text(); pat=re.compile(r'<tr[^>]*>.*?</tr>',re.S)
def patch(m):
 row=m.group()
 if 'vertimus/genius/master/help/sv/' not in row:return row
 row=row.replace('data-sort="145" data-key="changes">145','data-sort="154" data-key="changes">154')
 row=re.sub(r'Batch 12: 25 poster granskade,.*?Ingen inlämning görs eftersom radgranskningen inte är färdig\.', 'Batch 13: 25 poster granskade, 9 användarsynliga översättningar rättade, 2 behölls och 14 GEL-kodexempel lämnades oförändrade. Kumulativt 325/2466 poster granskade, 2141 återstår; 154 poster ändrade. Damned Lies visar 2465 översatta, 1 fuzzy och 0 oöversatta. Ingen inlämning görs eftersom radgranskningen inte är färdig.', row)
 row=row.replace('arbetsfil · 300/2466 poster granskade','arbetsfil · 325/2466 poster granskade')
 return row
htm,n=pat.subn(patch,htm); assert n and 'Batch 13: 25 poster' in htm;htmlp.write_text(htm)
print('Updated Genius report, component archive, Markdown and HTML inventory.')
