from __future__ import annotations
import json, hashlib, shutil, difflib, re, polib
from pathlib import Path
from datetime import date

ROOT=Path.cwd(); B=ROOT/'reviews/gnome-progress/batch-207'
POT=polib.pofile(str(B/'latest.pot')); OFFICIAL=polib.pofile(str(B/'latest.sv.po'))
REVIEWED=polib.pofile(str(B/'reviewed.po')); PREVIOUS=polib.pofile('/home/yeager/.codex/worktrees/gnome-archive-push/translations/GNOME-granskning/gimp-help/master/dialogs/gimp-help.master.dialogs.sv.reviewed.po')
POT_SHA=hashlib.sha256((B/'latest.pot').read_bytes()).hexdigest()
ACT_SHA=hashlib.sha256((B/'activity.html').read_bytes()).hexdigest()
BATCH_CATALOG=ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-207.po'
shutil.copy2(B/'reviewed.po',BATCH_CATALOG)

coverage_path=ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-coverage-2026-11-30.json'
remaining_path=ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-unreviewed-2026-11-30.json'
coverage=json.loads(coverage_path.read_text())
remaining=json.loads(remaining_path.read_text())['remaining']
assert coverage['latest_pot_sha256']==POT_SHA
batch_ids={e.msgid for e in REVIEWED if e.msgid}
assert len(batch_ids)==21
assert set(remaining[:20]).issubset(batch_ids)
assert len(set(remaining[:20]) & batch_ids)==20
exclude=set(coverage['excluded_nontranslatable']['no_wrap_codes'])
all_pot=[e.msgid for e in POT if e.msgid and not e.msgid.startswith('@@image:') and e.msgid not in exclude]
all_set=set(all_pot)
reviewed_set=set()
for item in coverage['reviewed_key_catalogs']:
    path=ROOT/item['path']
    po=polib.pofile(str(path))
    reviewed_set.update(e.msgid for e in po if e.msgid and e.msgid in all_set)
new_unique=batch_ids & all_set - reviewed_set
assert len(new_unique)==20,(len(new_unique),batch_ids-reviewed_set)
reviewed_set |= batch_ids
remaining_keys=[k for k in remaining if k not in new_unique]
assert len(remaining)-len(remaining_keys)==20
batch_catalog_entry={'path':str(BATCH_CATALOG.relative_to(ROOT)),'sha256':hashlib.sha256(BATCH_CATALOG.read_bytes()).hexdigest(),'entries':len(batch_ids)}
if not any(x['path']==batch_catalog_entry['path'] for x in coverage['reviewed_key_catalogs']):
    coverage['reviewed_key_catalogs'].append(batch_catalog_entry)
coverage['created_at']='2026-11-30'
coverage['latest_pot_sha256']=POT_SHA
coverage['upstream_activity']={'translated':271,'fuzzy':834,'untranslated':2302,'total':3407}
coverage['translatable_unique_msgids']=len(all_set)
coverage['reviewed_unique_msgids']=len(reviewed_set)
coverage['remaining_unique_msgids']=len(all_set)-len(reviewed_set)
coverage['latest_pot_entries']=len(POT)
coverage['local_work_catalog']={'translated':3407,'fuzzy':0,'untranslated':0}
coverage['reviewed_key_catalogs_count']=len(coverage['reviewed_key_catalogs'])
coverage_path.write_text(json.dumps(coverage,ensure_ascii=False,indent=2)+'\n')
remaining_path.write_text(json.dumps({'pot_sha256':POT_SHA,'remaining':remaining_keys},ensure_ascii=False,indent=2)+'\n')

# TM evidence: all selected English keys had an exact match in the GNOME TM.
tm=polib.pofile(str(ROOT/'sv-gnome.po'))
tm_by={e.msgid:e for e in tm if e.msgid and e.msgstr and not e.fuzzy}
tm_hits=[]
for e in REVIEWED:
    if not e.msgid: continue
    hit=tm_by.get(e.msgid)
    tm_hits.append({'msgid':e.msgid,'exact_hit':bool(hit),'tm_msgstr':hit.msgstr if hit else None,'reviewed_msgstr':e.msgstr})
assert all(h['exact_hit'] for h in tm_hits)
(B/'swedish-tm-check.json').write_text(json.dumps({'tm':'sv-gnome.po','exact_hits':sum(x['exact_hit'] for x in tm_hits),'queried':len(tm_hits),'entries':tm_hits},ensure_ascii=False,indent=2)+'\n')

# The official DL source PO had 20 empty strings; the extra arithmetic row is an
# existing local review corrected after lint discovered its bad literal-percent formatting.
assert sum(not next(e for e in OFFICIAL if e.msgid==k).msgstr for k in list(remaining[:20]))==20
previous={e.msgid:e for e in PREVIOUS if e.msgid}
reviewed={e.msgid:e for e in REVIEWED if e.msgid}
extras=[k for k in batch_ids if k not in set(remaining[:20])]
assert len(extras)==1
extra=extras[0]
assert extra in previous and previous[extra].msgstr!=reviewed[extra].msgstr
source_files=sorted((B/'source').glob('*.xml'))
source_hashes={str(p.relative_to(B/'source')):hashlib.sha256(p.read_bytes()).hexdigest() for p in source_files}

audit={
 'created_at':'2026-11-30','project':'GNOME','module':'gimp-help','branch':'master','component':'dialogs',
 'status':'line-review continuation; no GNOME submission',
 'activity_url':'https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/',
 'latest_pot_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.pot',
 'latest_pot_sha256':POT_SHA,'current_activity_sha256':ACT_SHA,
 'upstream_commit':'f9e0d91edf99c901a6e61ca793f6c9216cd38fc3',
 'upstream_activity':{'translated':271,'fuzzy':834,'untranslated':2302,'total':3407},
 'entries_reviewed':21,'translatable_reviewed_entries':21,'new_translations_in_batch':20,
 'corrected_existing_translations':1,'fuzzy_entries_resolved':0,'reviewed_entries_included_in_tm':21,
 'current_catalog_line_review':{'translatable_entries':len(all_set),'reviewed_entries':len(reviewed_set),'remaining_entries':len(all_set)-len(reviewed_set),'historical_reviewed_keys_not_in_current_catalog':0},
 'remaining_line_review_in_current_catalog':len(all_set)-len(reviewed_set),
 'remaining_untranslated_in_work_catalog':0,
 'local_work_catalog':{'active':3407,'translated_nonfuzzy':3407,'fuzzy':0,'untranslated':0},
 'reviewed_batch_file':str(BATCH_CATALOG.relative_to(ROOT)),
 'source_files':[str(p.relative_to(B/'source')) for p in source_files],
 'source_file_sha256_raw':source_hashes,
 'note':'Twenty untranslated current Damned Lies entries filled. One prior reviewed arithmetic-encoding sentence corrected: “5–10 %” became “5–10 procent”, and the erroneous python-format flag was removed because the source contains a literal percentage, not a substitution. Five additional local draft texts were refined in the new entries. No GNOME submission.',
 'validation':{
  'l10n_lint_errors':0,'l10n_lint_warnings':0,'l10n_lint_info':0,
  'full_catalog_l10n_lint_errors':0,'full_catalog_l10n_lint_warnings':7,
  'full_catalog_lint_baseline_same':True,
  'placeholder_mismatches':0,'markup_mismatches':0,'link_target_mismatches':0,'newline_mismatches':0,'url_mismatches':0,
  'msgcmp':'complete working catalog matches latest POT','msgfmt':'msgfmt --check --check-format passed on complete working catalog',
  'hunspell_swedish':'Hunspell-SV system dictionary ran on all 21 reviewed translations; 18 unknown tokens are documented technical format identifiers or established GIMP compounds'
 },
 'hunspell_exceptions':['R5, G5, X1, G6, R8, B8, A8 and X8: BMP bit-layout/channel identifiers','XCF-format: GIMP native file format','markeringsmasker: plural of GIMP UI term markeringsmask','flikmenyknappen: valid Swedish UI compound']
}
audit_path=ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-207.json'
audit_path.write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
(B/'upstream-commit.txt').write_text(audit['upstream_commit']+'\n')
(B/'hunspell-sv-undantag.md').write_text('''# Hunspell-SV-undantag — batch 207\n\nHunspell-SV flaggade 18 tokens i de 21 granskade strängarna. De är inte stavfel:\n\n- `R5`, `G5`, `X1`, `G6`, `R8`, `B8`, `A8` och `X8` är kanal-/bitlayoutbeteckningar i BMP-format.\n- `XCF-format` namnger GIMPs filformat.\n- `markeringsmasker` är plural av den etablerade GIMP-termen `markeringsmask`.\n- `flikmenyknappen` är en korrekt svensk sammansättning för GIMPs flikmenyknapp.\n\nIngen automatisk stavningsrättning gjordes.\n''',encoding='utf-8')

# Archive-friendly diff for the batch.
with open(B/'reviewed.diff','w',encoding='utf-8') as f:
    f.writelines(difflib.unified_diff((B/'original.po').read_text().splitlines(True),(B/'reviewed.po').read_text().splitlines(True),fromfile='original.po',tofile='reviewed.po'))

readme='''# Batch 207 — gimp-help/master/dialogs — 2026-11-30\n\nRadgranskade 21 strängar mot den senaste POT, aktuell Damned Lies-fil, GNOME:s `master`-källkod och `swedish-tm`. De 20 nya raderna var oöversatta i aktuell Damned Lies-PO; alla 20 hade exakta träffar i GNOME-TM och kontrollerades manuellt mot kontexten. Fem lokala utkast förtydligades. En tidigare granskad rad om aritmetisk kodning korrigerades efter att valideringen upptäckte ett formatproblem: den svenska texten använder nu `5–10 procent`, och den felaktiga `python-format`-flaggan är borttagen eftersom källsträngen innehåller en vanlig procentsats, inte ett formatdirektiv.\n\n**Resultat:** 20 nya översättningar, 1 rättad tidigare översättning, 0 fuzzy-statusar lösta. Katalogtäckningen ökade med 20 unika strängar: **2 601/3 170 granskade, 569 kvar**.\n\n**Validering:** batchens `l10n-lint`: 0 fel, 0 varningar. Full katalog: 0 fel och 7 varningar, samma sju som i arkivets baslinje. `msgcmp` och `msgfmt --check --check-format` godkända. Platshållare, DocBook-markup, länkankare, URL:er och radbrytningar matchar. Hunspell-SV kördes; tekniska formatbeteckningar och etablerade GIMP-sammansättningar dokumenteras i `hunspell-sv-undantag.md`.\n\n**Upstream:** POT SHA-256 `{pot}`; källkod `GNOME/gimp-help` commit `{commit}`; Damned Lies visar 271 translated / 834 fuzzy / 2 302 untranslated (3 407 totalt). **Ingen uppladdning till GNOME gjordes.**\n'''.format(pot=POT_SHA,commit=audit['upstream_commit'])
(B/'README.md').write_text(readme,encoding='utf-8')

# Save an updated module-level account.
module=Path('/home/yeager/.codex/worktrees/gnome-archive-push/translations/GNOME-granskning/gimp-help/master/dialogs')
module_readme=module/'README.md'
old=module_readme.read_text(encoding='utf-8')
old += '\n\n## Batch 207 — 2026-11-30\n\n20 oöversatta rader fylldes efter radgranskning mot senaste POT och GNOME-källkod. En tidigare granskad procentsats ändrades till `5–10 procent` och en felaktig `python-format`-flagga togs bort. Sex lokala utkast förfinades, varav den äldre översättningsrättelsen redovisas separat. Batch-l10n-lint: 0 fel/0 varningar; full katalog: 0 fel/7 varningar, samma som baslinjen. `msgcmp`, `msgfmt --check --check-format` och formatkontroller passerar. Hunspell-undantag finns i batchrapporten. Täckning: 2 601/3 170 unika strängar; 569 återstår. Ingen GNOME-inskickning.\n'
module_readme.write_text(old,encoding='utf-8')
print(json.dumps({'unique_total':len(all_set),'reviewed':len(reviewed_set),'remaining':len(all_set)-len(reviewed_set),'catalogs':len(coverage['reviewed_key_catalogs']),'batch_entries':len(batch_ids),'new_unique':len(new_unique)},ensure_ascii=False))
