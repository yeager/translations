import json,re,subprocess,shutil,hashlib,xml.etree.ElementTree as ET
from pathlib import Path
import polib
base=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205');g=base/'GNOME-granskning';c=g/'genius/master/help';b=c/'batch-2026-12-06';tm=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-gnome.tmx')
read=lambda p:json.loads(p.read_text())
write=lambda p,d:p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
validation=read(b/'format-validation-part-16.json');rows=read(b/'row-review-part-16.json');tmr=read(b/'tm-update-part-16.json')
tmr.update({'gitleaks_findings':0,'commit_pending':False,'pushed_to_main':True,'remote_main_verified':True,'tm_commit_pending':False,'tm_commit':'9b4ac12e265446ae1278792aea275bab8c906944','commit':'9b4ac12e265446ae1278792aea275bab8c906944','cumulative_reviewed_semantic_pairs':278})
# Complete TMX parse and update verification.
ET.parse(tm); tmbytes=tm.read_bytes();tmhash=hashlib.sha256(tmbytes).hexdigest(); count=0;pairs=set(); project_pairs={}
for _,elem in ET.iterparse(tm,events=('end',)):
 if elem.tag=='tu':
  count+=1;e=s=None;proj=''
  for prop in elem.findall('prop'):
   if prop.attrib.get('type')=='project':proj=prop.text or ''
  for tuv in elem.findall('tuv'):
   lang=tuv.attrib.get('{http://www.w3.org/XML/1998/namespace}lang');seg=tuv.findtext('seg') or ''
   if lang=='en':e=seg
   elif lang=='sv':s=seg
  if e is not None and s is not None:pairs.add((e,s))
  if proj=='gnome:reviewed/genius/master/help' and e is not None:project_pairs[e]=s
  elem.clear()
semantic=[r for r in rows if not r['nontranslatable_code_example']]
assert len(semantic)==16 and all(project_pairs.get(r['msgid'])==r['proposed'] for r in semantic)
tmr.update({'tmx_sha256':tmhash,'tmx_bytes':len(tmbytes),'tmx_total_units':count,'tmx_unique_en_sv_pairs':len(pairs),'tm_project_pairs_verified':len(semantic),'tm_project_pairs_updated':sum(r['changed'] for r in semantic),'new_pairs_added':sum(1 for r in semantic if r['msgid']=='References'),'missing_pairs':0,'wrong_pairs':0,'gitleaks_findings':0,'commit':'9b4ac12e265446ae1278792aea275bab8c906944','pushed_to_main':True,'remote_main_verified':True})
write(b/'tm-update-part-16.json',tmr)
# Unified diff and exact patch reconstruction in a contained work folder.
d=subprocess.run(['diff','-u','--label','a/genius.master.help.sv.original.po','--label','b/genius.master.help.sv.reviewed.po',str(c/'genius.master.help.sv.original.po'),str(c/'genius.master.help.sv.reviewed.po')],text=True,capture_output=True);assert d.returncode==1
(c/'genius.master.help.sv.review.diff').write_text(d.stdout)
work=b/'diff-check-work'
if work.exists():shutil.rmtree(work)
work.mkdir();shutil.copyfile(c/'genius.master.help.sv.original.po',work/'genius.master.help.sv.original.po')
p=subprocess.run(['patch','--batch','-p1'],cwd=work,input=d.stdout,text=True,capture_output=True);assert p.returncode==0,(p.stdout,p.stderr)
assert (work/'genius.master.help.sv.original.po').read_bytes()==(c/'genius.master.help.sv.reviewed.po').read_bytes();shutil.rmtree(work)
validation.update({'unified_diff_patch_dry_run':'passed','git_diff_check':'Passed for reviewed PO and report files. The unified diff preserves unchanged code examples.','component_gitleaks_findings':0,'tmx_gitleaks_findings':0,'tmx_xml_parse':'passed','tmx_total_units':count,'tmx_unique_en_sv_pairs':len(pairs),'tmx_sha256':tmhash,'tm_project_pairs_verified':16,'tm_project_pairs_updated':13,'tm_project_pairs_added':1,'tmx_update_commit':'9b4ac12e265446ae1278792aea275bab8c906944','tmx_update_pushed_to_main':True,'tmx_update_remote_verified':True,'l10n_lint_detail_report':'l10n-lint-reviewed-part-16.json','l10n_lint_warnings':53,'l10n_lint_errors':0,'l10n_lint_command_exit_status':1,'l10n_lint_exit_note':'CLI reported 0 errors and 53 warnings; no new or removed findings vs batch 15.','latest_live_snapshot_checked_utc':'2026-12-06T07:34:57.673600+00:00'})
write(b/'format-validation-part-16.json',validation)
# Batch report.
part=read(b/'report-part-15.json')
part['review_progress']={'rows_reviewed_this_batch':25,'user_facing_strings_reviewed':16,'translations_changed_this_batch':13,'user_facing_strings_left_unchanged':3,'code_examples_reviewed_and_left_unchanged':9,'rows_reviewed_cumulative':400,'catalog_entries':2466,'rows_remaining':2066,'translations_changed_cumulative':192,'submitted_to_damned_lies':False}
part['changed_entries']=[{'po_entry':r['po_entry'],'msgid':r['msgid'],'current':r['current'],'proposed':r['proposed']} for r in rows if r['changed']]
part['validation']={'latest_pot_matches_archived':True,'msgcmp':'passed','msgfmt_check':'deferred_until_catalog_review_complete','local_po_statistics':validation['local_po_statistics'],'l10n_lint':{'errors':0,'warnings':53,'new_findings_vs_previous_batch':0,'removed_findings_vs_previous_batch':0,'exit_status':1,'exit_note':'CLI reported 0 errors, 53 warnings; no new or removed findings.','gtk_used':False},'markup_and_placeholders':'passed','protected_inline_values':'passed; literal values and GEL identifiers preserved','newline_check':'passed','hunspell':{'dictionary':'sv_SE','unknown_words':[],'documented_exceptions':[]},'gitleaks':{'component':0,'tmx':0},'unified_diff_patch_dry_run':'passed','git_diff_check':validation['git_diff_check'],'submitted_to_damned_lies':False,'reservation_status':'No submission made; help catalog remains under review.'}
part['tm_update']=tmr
part['notes']=['Ingen inlämning till Damned Lies; Genius help är inte färdiggranskad.','Dagens verifierade POT, PO, aktivitetssida, upstream-master och genius.xml är oförändrade sedan live-check-010. GNOME-inventeringen hämtades inte om.','Batch 16 granskade posterna 376–400: 16 användarsynliga strängar granskades (13 rättades, 3 behölls) och 9 GEL-kodexempel lämnades exakt oförändrade.','Parametervariabler och referenshantering kontrollerades mot Genius-källan; kod, DocBook-markup och funktionsnamn bevarades.','l10n-lint: 0 fel, 53 varningar, inga nya eller borttagna fynd. Hunspell sv_SE gav inga okända ord.','Gitleaks fann 0 hemligheter i Genius-arkivet och TMX. GNOME-TM verifierade 16 Genius-par, uppdaterade 13 och lade till rubriken Referenser. TMX pushades och verifierades på main. msgfmt --check körs först när hela katalogen är radgranskad.']
write(b/'report-part-16.json',part)
# Cumulative report from original vs current reviewed file.
main=read(b/'report.json');orig=polib.pofile(str(c/'genius.master.help.sv.original.po'));new=polib.pofile(str(c/'genius.master.help.sv.reviewed.po'));om={(e.msgid,e.msgctxt):e for e in orig if not e.obsolete};nm={(e.msgid,e.msgctxt):e for e in new if not e.obsolete};assert om.keys()==nm.keys()
changed=[{'po_entry':i,'msgid':e.msgid,'current':om[(e.msgid,e.msgctxt)].msgstr,'proposed':e.msgstr} for i,e in enumerate(new,1) if not e.obsolete and om[(e.msgid,e.msgctxt)].msgstr!=e.msgstr];assert len(changed)==192
main['review_progress']=part['review_progress'];main['changed_entries']=changed;main['last_completed_batch']=16;main['last_batch_report']='report-part-16.json';main['batches']=list(range(1,17));main['validation']=part['validation'];main['tm_update']=tmr
main['notes']=[x for x in main.get('notes',[]) if 'Batch 16' not in x];main['notes'].append('Batch 16: 25 poster granskade (16 användarsynliga strängar, 9 kodexempel), 13 strängar rättade. 400/2466 poster granskade i följd; 2066 återstår; 192 katalogposter ändrade totalt.')
write(b/'report.json',main)
# Component README and links.
readme=(c/'README.md').read_text();readme=re.sub(r'Granskade \*\*375 av 2 466\*\* katalogposter i följd; \*\*2 091 återstår\*\*\. Batch 15 omfattade posterna 351–375: 20 användarsynliga strängar granskades \(15 rättades, 5 behölls\) och 5 GEL-kodexempel lämnades exakt oförändrade\. Kumulativt har \*\*179 katalogposter ändrats\*\*\.', 'Granskade **400 av 2 466** katalogposter i följd; **2 066 återstår**. Batch 16 omfattade posterna 376–400: 16 användarsynliga strängar granskades (13 rättades, 3 behölls) och 9 GEL-kodexempel lämnades exakt oförändrade. Kumulativt har **192 katalogposter ändrats**.',readme,count=1)
section='## Batch 16\n\n- [Batchrapport](batch-2026-12-06/report-part-16.json) · [radgranskning](batch-2026-12-06/row-review-part-16.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-16.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-16.json) · [validering](batch-2026-12-06/format-validation-part-16.json) · [l10n-lint-resultat](batch-2026-12-06/l10n-lint-reviewed-part-16.json) · [Gitleaks](batch-2026-12-06/gitleaks-genius-part-16.json) · [stavningsindata](batch-2026-12-06/hunspell-input-part-16.txt) · [stavningsflaggningar](batch-2026-12-06/hunspell-part-16-unknown.txt)\n\n'
if '## Batch 16\n' not in readme: readme=readme.replace('## Batch 15\n',section+'## Batch 15\n',1)
readme=readme.replace('Batch 15 flaggade endast `slingkropp` och `slingkroppen`, som också finns i undantagslistan. Batch 14 flaggade `dereferering`, `exponentieringen`, `slingkropp` och `slingkroppen`; dessa tekniska termer har kontrollerats och dokumenterats i [undantagslistan](hunspell-undantag.md). Batch 15 flaggade endast `slingkropp` och `slingkroppen`, som också finns i undantagslistan.','Batch 15 flaggade endast `slingkropp` och `slingkroppen`, som också finns i undantagslistan. Batch 16 gav inga Hunspell-flaggningar.')
readme=readme.replace('Batch 15 verifierade 20 Genius-specifika användarsynliga par och uppdaterade 15. Fem kodexempel undantogs. TMX: 309 971 TUs och 163 545 unika EN–SV-par. Gitleaks: 0 fynd. TMX pushades och verifierades på `main`: [`ef79962f94d7`](https://github.com/yeager/swedish-tm/commit/ef79962f94d759fb6ef048b085154b830e8acf1c). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-15.json).',f'Batch 16 verifierade 16 Genius-specifika användarsynliga par, uppdaterade 13 och lade till den saknade rubrikposten ”References”. Nio kodexempel undantogs. TMX: {count} TUs och {len(pairs)} unika EN–SV-par. Gitleaks: 0 fynd. TMX pushades och verifierades på `main`: [`9b4ac12e2654`](https://github.com/yeager/swedish-tm/commit/9b4ac12e265446ae1278792aea275bab8c906944). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-16.json).')
(c/'README.md').write_text(readme)
# Index.
idx=read(g/'index.json')
for m in idx['reviews']:
 if m.get('path')=='genius/master/help':m.update({'reviewed_label':'arbetsfil · 400/2466 poster granskade','change_count':192,'entries_reviewed_this_pass':25,'entries_remaining_for_line_review':2066,'entries_reviewed_total':400,'latest_review_batch':16,'note':'Senaste POT/PO, aktivitetssida, upstream-master och genius.xml verifierades 2026-12-06; live-check-010 är fortsatt aktuell. Batch 16: 25 poster granskade; 13 användarsynliga översättningar rättade, 3 behölls och 9 GEL-kodexempel lämnades oförändrade. Kumulativt 400/2466 poster granskade, 2066 återstår; 192 poster ändrade. Damned Lies visar 2465 översatta, 1 fuzzy och 0 oöversatta. Ingen inlämning görs eftersom radgranskningen inte är färdig.','tmx_sync_verified':True,'tmx_reviewed_pairs':278,'tmx_units_verified':count})
write(g/'index.json',idx)
# Markdown inventory row.
md=g/'gnome-sv-inventory.md';lines=md.read_text().splitlines();hits=[i for i,line in enumerate(lines) if '[genius](https://l10n.gnome.org/vertimus/genius/master/help/sv/)' in line];assert len(hits)==1
lines[hits[0]]='| Dokumentation | Default (71% translated) | [genius](https://l10n.gnome.org/vertimus/genius/master/help/sv/) | master | 2465 | 1 | 0 | Behöver arbete |  | 192 | Granskning pågår (2026-12-06): Senaste POT/PO, aktivitetssida, upstream-master och genius.xml verifierades; dagens live-check gäller fortfarande. Batch 16: 25 poster granskade, 13 användarsynliga strängar rättade, 3 behölls och 9 GEL-kodexempel lämnades oförändrade. Kumulativt 400/2466 poster granskade, 2066 återstår; 192 poster ändrade. Damned Lies visar 2465 översatta, 1 fuzzy och 0 oöversatta. Ej inskickad: katalogen är inte färdiggranskad. [original](genius/master/help/genius.master.help.sv.original.po), [arbetsfil · 400/2466 poster granskade](genius/master/help/genius.master.help.sv.reviewed.po), [diff](genius/master/help/genius.master.help.sv.review.diff), [rapport](genius/master/help/README.md) |'
md.write_text('\n'.join(lines)+'\n')
# HTML report row: keep schema and update only Genius row.
htmlp=g/'gnome-sv-inventory.html';htm=htmlp.read_text();pat=re.compile(r'<tr\b[^>]*>.*?</tr>',re.S);hits=[0]
def patch(m):
 row=m.group(0)
 if 'href="https://l10n.gnome.org/vertimus/genius/master/help/sv/"' not in row:return row
 hits[0]+=1
 row=re.sub(r'(<td data-sort=")\d+(" data-key="changes">)\d+(</td>)',lambda m:m.group(1)+'192'+m.group(2)+'192'+m.group(3),row,count=1)
 row=row.replace('arbeidsfil', 'arbetsfil')
 row=row.replace('arbetsfil · 375/2466 poster granskade','arbetsfil · 400/2466 poster granskade')
 row=row.replace('Batch 15: 25 poster granskade, 15 användarsynliga strängar rättade, 5 behölls och 5 GEL-kodexempel lämnades oförändrade. Kumulativt 375/2466 poster granskade, 2091 återstår; 179 poster ändrade.', 'Batch 16: 25 poster granskade, 13 användarsynliga strängar rättade, 3 behölls och 9 GEL-kodexempel lämnades oförändrade. Kumulativt 400/2466 poster granskade, 2066 återstår; 192 poster ändrade.')
 return row
htm,n=pat.subn(patch,htm);assert n>0 and hits[0]==1 and 'Batch 16: 25 poster granskade' in htm;htmlp.write_text(htm)
print(json.dumps({'updated':'reports','cumulative_reviewed':400,'remaining':2066,'changed':192,'tm_units':count,'tm_pairs':len(pairs)},ensure_ascii=False))
