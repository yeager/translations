import json, re
from pathlib import Path
base=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205')
g=base/'GNOME-granskning'
c=g/'genius/master/help'; b=c/'batch-2026-12-06'
read=lambda p: json.loads(p.read_text())
write=lambda p,d: p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
part11=read(b/'report-part-11.json'); validation=read(b/'format-validation-part-12.json'); rows=read(b/'row-review-part-12.json'); change_rows=read(b/'review-changes-part-12.json'); tm=read(b/'tm-update-part-12.json')
changed=[{'po_entry':r['po_entry'],'msgid':r['msgid'],'current':r['current'],'proposed':r['proposed']} for r in rows if r['changed']]
part=dict(part11)
part['review_progress']={'rows_reviewed_this_batch':25,'user_facing_strings_reviewed':13,'translations_changed_this_batch':11,'user_facing_strings_left_unchanged':2,'code_examples_reviewed_and_left_unchanged':12,'rows_reviewed_cumulative':300,'catalog_entries':2466,'rows_remaining':2166,'translations_changed_cumulative':145,'submitted_to_damned_lies':False}
part['changed_entries']=changed
part['validation']={
 'latest_pot_matches_archived':True,'msgcmp':'passed','msgfmt_check':'deferred_until_catalog_review_complete','local_po_statistics':validation['local_po_statistics'],
 'l10n_lint':{'errors':validation['l10n_lint_errors'],'warnings':validation['l10n_lint_warnings'],'new_findings_vs_previous_batch':validation['new_l10n_lint_findings_vs_part_11'],'removed_findings_vs_previous_batch':validation['removed_l10n_lint_findings_vs_part_11'],'gtk_used':False},
 'markup_and_placeholders':'passed','hunspell':{'dictionary':'sv_SE','unknown_words':validation['hunspell_unknown_words'],'documented_exceptions':validation['hunspell_documented_exceptions']},
 'gitleaks':{'component':validation['component_gitleaks_findings'],'tmx':validation['tmx_gitleaks_findings']},'submitted_to_damned_lies':False,
 'reservation_status':part11['validation']['reservation_status']}
part['tm_update']=tm
part['notes']=[
 'Ingen inlämning till Damned Lies; Genius help är inte färdiggranskad.',
 'Aktuell POT, svensk PO, upstream master och genius.xml verifierades tidigare i dag och matchar live-check-008; dagsinventeringen hämtades inte på nytt.',
 'Batch 12 omfattade posterna 276–300: 13 beskrivningar granskades (11 rättades, 2 behölls) och 12 GEL-kodexempel lämnades exakt oförändrade.',
 'Konjugattransponat, komplexkonjugat och transponat kontrollerades mot svensk Genius-terminologi och en svensk matematisk ordbok; stavningsundantagen dokumenteras.',
 'Ingen msgfmt --check; den körs först när hela katalogen är radgranskad.'
]
write(b/'report-part-12.json',part)
main=read(b/'report.json')
main['review_progress']=part['review_progress']
# Rebuild the cumulative change list from the authoritative original and reviewed PO files.
import polib
orig=polib.pofile(str(c/'genius.master.help.sv.original.po')); reviewed=polib.pofile(str(c/'genius.master.help.sv.reviewed.po'))
old={(e.msgid,e.msgctxt):e for e in orig if not e.obsolete}; new={(e.msgid,e.msgctxt):e for e in reviewed if not e.obsolete}
assert old.keys()==new.keys()
main['changed_entries']=[{'po_entry':i,'msgid':e.msgid,'current':old[(e.msgid,e.msgctxt)].msgstr,'proposed':e.msgstr} for i,e in enumerate(reviewed,1) if not e.obsolete and old[(e.msgid,e.msgctxt)].msgstr!=e.msgstr]
assert len(main['changed_entries'])==145
main['last_completed_batch']=12;main['last_batch_report']='report-part-12.json';main['batches']=list(range(1,13))
main['validation']=part['validation']
main['tm_update']=tm
main['tm_update']['commit_pending']=True
main['tm_update']['pushed_to_main']=True
main['tm_update']['remote_main_verified']=True
main['tm_update']['review_batch']=12
main['tm_update']['commit_pending']=False
main['tm_update']['tm_commit_pending']=False
main['tm_update']['tm_commit']='0644dde60f53ea1b75f5d9979ca378a0149d4723'
main['tm_update']['commit']='0644dde60f53ea1b75f5d9979ca378a0149d4723'
main['notes']=[n for n in main.get('notes',[]) if 'Batch 12' not in n]
main['notes'].append('Batch 12: 25 poster granskade (13 beskrivningar, 12 kodexempel), 11 översättningar rättade. 300/2466 poster granskade i följd; 2166 återstår; 145 strängar har ändrats totalt.')
write(b/'report.json',main)

# Per-component status and metrics.
readme=(c/'README.md').read_text()
readme=readme.replace('Granskade **275 av 2 466** katalogposter; **2 191 återstår**. Batch 11 omfattade posterna 251–275: samtliga 12 användarsynliga strängar rättades och 13 operatoruttryck lämnades exakt oförändrade. Kumulativt har **134 katalogposter ändrats**.', 'Granskade **300 av 2 466** katalogposter i följd; **2 166 återstår**. Batch 12 omfattade posterna 276–300: 13 användarsynliga strängar granskades (11 rättades, 2 behölls) och 12 GEL-operatoruttryck lämnades exakt oförändrade. Kumulativt har **145 katalogposter ändrats**.')
readme=readme.replace('Katalogen är **inte färdiggranskad** och har inte skickats till Damned Lies. Den får därför inget klar-X.', 'Katalogen är **inte färdiggranskad** och har inte skickats till Damned Lies. Den får därför inget klar-X.')
readme=readme.replace('## Batch 11\n', '## Batch 12\n\n- [Batchrapport](batch-2026-12-06/report-part-12.json) · [radgranskning](batch-2026-12-06/row-review-part-12.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-12.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-12.json) · [validering](batch-2026-12-06/format-validation-part-12.json) · [stavningsindata](batch-2026-12-06/hunspell-input-part-12.txt) · [stavningsflaggningar](batch-2026-12-06/hunspell-part-12-unknown.txt)\n\n## Batch 11\n')
readme=readme.replace('`l10n-lint --language sv`: 0 fel, 53 varningar; inga nya eller borttagna fynd jämfört med batch 10.', '`l10n-lint --language sv`: 0 fel, 53 varningar; inga nya eller borttagna fynd jämfört med föregående batch.')
readme=readme.replace('Batch 11 verifierade och uppdaterade 12 Genius-specifika användarsynliga par. Tretton kodexempel undantogs. TMX: 309 971 TUs och 163 545 unika EN–SV-par. Gitleaks: 0 fynd.', 'Batch 12 verifierade 13 Genius-specifika användarsynliga par och uppdaterade 11. Tolv kodexempel undantogs. TMX: 309 971 TUs och 163 545 unika EN–SV-par. Gitleaks: 0 fynd.')
readme=readme.replace('[`d00c004a70dc837b929e57764bbc22a580be7655`](https://github.com/yeager/swedish-tm/commit/d00c004a70dc837b929e57764bbc22a580be7655)', '[commit-ID fylls i efter push]')
readme=readme.replace('Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-11.json).', 'Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-12.json).')
(c/'README.md').write_text(readme)

# Correct and expand spelling exceptions.
h=(c/'hunspell-undantag.md').read_text()
add='- `komplexkonjugat` — matematisk term för ett komplext konjugat.\n- `konjugattransponatet` — etablerad svensk benämning på en matris transponerad och komplexkonjugerad.\n- `transponat` — svensk matematisk term för en transponerad matris.\n'
if '`konjugattransponatet`' not in h:h=h.rstrip()+'\n'+add
(c/'hunspell-undantag.md').write_text(h)

# Terminology note.
term=g/'TERMINOLOGI.md'; t=term.read_text()
key='- **greater than or equal operator** → **operator för större än eller lika med**.\n'
if key in t and '**conjugate transpose**' not in t:
 t=t.replace(key,key+'- **conjugate transpose** → **konjugattransponat**; verbfrasen *matrix conjugate transpose* återges som *konjugattransponatet av en matris*.\n- **complex conjugate** → **komplexkonjugat**.\n- **matrix transpose** → **transponat**; i förklarande text kan också användas *transponering*.\n')
term.write_text(t)

# Update index item.
idx=read(g/'index.json')
for m in idx['reviews']:
 if m.get('path')=='genius/master/help':
  m['reviewed_label']='arbetsfil · 300/2466 poster granskade';m['change_count']=145;m['entries_reviewed_this_pass']=25;m['entries_remaining_for_line_review']=2166;m['entries_reviewed_total']=300;m['latest_review_batch']=12;m['note']='Aktuell POT/PO, aktivitetssida, upstream-master och genius.xml verifierades 2026-12-06; POT-hash och commit matchar dagens snapshot. Batch 12: 25 poster granskade, 11 användarsynliga översättningar rättade, 2 befintliga översättningar behölls och 12 GEL-operatorsexempel lämnades oförändrade. Kumulativt 300/2466 poster granskade, 2166 återstår; 145 poster ändrade. Damned Lies visar 2465 översatta, 1 fuzzy och 0 oöversatta. Ingen inlämning görs eftersom radgranskningen inte är färdig.'
  m['tmx_sync_verified']=True;m['tmx_reviewed_pairs']=213;m['tmx_units_verified']=213
write(g/'index.json',idx)

# Update markdown inventory row.
md=g/'gnome-sv-inventory.md'; text=md.read_text()
old='Granskning pågår (2026-12-06): Aktuell POT/PO, aktivitetssida, upstream-master och genius.xml verifierades 2026-12-06; POT-hash och commit matchar dagens snapshot. Batch 11: 25 poster granskade, 12 användarsynliga översättningar rättade och 13 GEL-operatorsexempel lämnade oförändrade. Kumulativt 275/2466 poster granskade, 2191 återstår; 134 poster ändrade. Damned Lies visar 2465 översatta, 1 fuzzy och 0 oöversatta. Ingen inlämning görs eftersom radgranskningen inte är färdig. [original](genius/master/help/genius.master.help.sv.original.po), [arbetsfil · 275/2466 poster granskade](genius/master/help/genius.master.help.sv.reviewed.po), [diff](genius/master/help/genius.master.help.sv.review.diff), [notering](genius/master/help/README.md)'
new='Granskning pågår (2026-12-06): Aktuell POT/PO, aktivitetssida, upstream-master och genius.xml verifierades 2026-12-06; POT-hash och commit matchar dagens snapshot. Batch 12: 25 poster granskade, 11 användarsynliga översättningar rättade, 2 befintliga översättningar behölls och 12 GEL-operatorsexempel lämnades oförändrade. Kumulativt 300/2466 poster granskade, 2166 återstår; 145 poster ändrade. Damned Lies visar 2465 översatta, 1 fuzzy och 0 oöversatta. Ingen inlämning görs eftersom radgranskningen inte är färdig. [original](genius/master/help/genius.master.help.sv.original.po), [arbetsfil · 300/2466 poster granskade](genius/master/help/genius.master.help.sv.reviewed.po), [diff](genius/master/help/genius.master.help.sv.review.diff), [notering](genius/master/help/README.md)'
if old not in text: raise RuntimeError('inventory markdown old Genius row not found')
md.write_text(text.replace(old,new))

# Update corresponding HTML row only; keep live GNOME counts unchanged.
htmlp=g/'gnome-sv-inventory.html'; htm=htmlp.read_text()
pat=re.compile(r'<tr[^>]*>.*?</tr>',re.S)
def patchrow(match):
 row=match.group()
 if 'vertimus/genius/master/help/sv/' not in row:return row
 row=row.replace('data-sort="134" data-key="changes">134','data-sort="145" data-key="changes">145')
 row=row.replace('Batch 11: 25 poster granskade, 12 användarsynliga översättningar rättade och 13 GEL-operatorsexempel lämnade oförändrade. Kumulativt 275/2466 poster granskade, 2191 återstår; 134 poster ändrade.', 'Batch 12: 25 poster granskade, 11 användarsynliga översättningar rättade, 2 befintliga översättningar behölls och 12 GEL-operatorsexempel lämnades oförändrade. Kumulativt 300/2466 poster granskade, 2166 återstår; 145 poster ändrade.')
 row=row.replace('arbetsfil · 275/2466 poster granskade','arbetsfil · 300/2466 poster granskade')
 return row
htm,n=pat.subn(patchrow,htm)
if n<1 or 'Batch 12: 25 poster' not in htm:raise RuntimeError('inventory HTML Genius row update failed')
htmlp.write_text(htm)
print('Updated component report, JSON index, HTML and Markdown inventory.')
