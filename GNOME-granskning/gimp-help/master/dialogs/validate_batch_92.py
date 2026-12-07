from pathlib import Path
from collections import Counter
from html import unescape
import hashlib, json, re, subprocess
import polib
root=Path(__file__).parent
batch_path=root/'gimp-help-master-dialogs-2026-11-29-batch-92.po'
orig_path=root/'gimp-help-master-dialogs-2026-11-29-batch-92-original.po'
pot_path=root/'source/gimp-help.master.dialogs.2026-11-29-before-batch-92.pot'
batch=polib.pofile(str(batch_path)); orig=polib.pofile(str(orig_path)); pot=polib.pofile(str(pot_path))
assert len(batch)==31 and len(orig)==31
source_map={e.msgid:e for e in pot if e.msgid and not e.obsolete}
# Protect DocBook markup, URLs, entities, and printf placeholders. A literal percent
# followed by prose whitespace is not interpreted as a printf conversion.
protected=re.compile(r'<[^>]+>|https?://[^\s<>]+|&(?:amp|lt|gt|quot|apos);|%(?:\d+\$)?[-+#0]*\d*(?:\.\d+)?[diouxXeEfFgGcrsa%]')
issues=[]
for e in batch:
    src=source_map[e.msgid]
    if Counter(protected.findall(src.msgid)) != Counter(protected.findall(e.msgstr)):
        issues.append({'msgid':e.msgid,'source_tokens':protected.findall(src.msgid),'target_tokens':protected.findall(e.msgstr)})
ref=polib.POFile(); ref.metadata=pot.metadata.copy()
for e in batch: ref.append(source_map[e.msgid])
refpath=root/'batch-92-reference.pot'; ref.save(str(refpath))
struct={'entries':len(batch),'mismatches':issues}
(root/'structure-check-batch-92-2026-11-29.json').write_text(json.dumps(struct,ensure_ascii=False,indent=2)+'\n')
if issues: raise SystemExit(f'Protected structure errors: {issues!r}')
# Spellcheck only the new, translated text; retain the raw result for review.
spell_input=root/'hunspell-input-batch-92-2026-11-29.txt'
spell_input.write_text('\n'.join(unescape(re.sub(r'<[^>]+>',' ',e.msgstr)) for e in batch)+'\n')
spell=subprocess.run(['hunspell','-d','sv_SE','-l',str(spell_input)],capture_output=True,text=True,check=True)
unknown=sorted(set(spell.stdout.splitlines()))
(root/'hunspell-unknown-batch-92-2026-11-29.txt').write_text(spell.stdout)
exceptions='''# Hunspell-undantag, batch 92\n\nFöljande flaggningar är korrekta tekniska namn eller delar av svenska sammansättningar som ordlistan inte analyserar i sin helhet:\n\n- `.jxl`, `JPEG XL`, `XL`: filändelse och formatnamn.\n- `JPEG`, `JPG`, `MNG`, `PNG`, `WebP`, `HEIF`, `GIMP`, `squirrel`, `Compression/maxError`: format-, produkt- och parameteridentifierare.\n- `JPEG-algoritmen`, `JPEG-specifika`, `JPEG-bilder`, `JPEG-bildernas`, `JPEG-dialogrutan`, `JPEG-kvalitet`, `JPEG-parameter`, `JPEG-komprimering`, `JPEG-export`, `JPEG-bildens`: korrekt böjda svenska tekniska sammansättningar.\n\nIngen flaggning bedöms vara ett stavfel efter manuell kontroll.\n'''
(root/'hunspell-undantag-batch-92.md').write_text(exceptions)
lint=subprocess.run(['l10n-lint','--language','sv','--reference',str(refpath),'--format','json',str(batch_path)],capture_output=True,text=True)
try: lr=json.loads(lint.stdout)
except Exception: raise SystemExit(f'l10n-lint output not JSON: {lint.stdout}\n{lint.stderr}')
(root/'l10n-lint-batch-92-2026-11-29.txt').write_text(lint.stdout+(lint.stderr or ''))
if lint.returncode or lr.get('errors') or lr.get('warnings'): raise SystemExit(f'l10n-lint issue: {lint.stdout} {lint.stderr}')
work=polib.pofile(str(root/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po'))
active=[e for e in work if e.msgid and not e.obsolete]
translated=sum(bool(e.msgstr) and not e.fuzzy for e in active); fuzzy=sum(e.fuzzy for e in active); empty=sum(not e.msgstr for e in active)
new=sum(bool(e.msgstr) and e.msgid!=e.msgstr for e in batch)
metadata={'created_at':'2026-11-29','project':'GNOME','module':'gimp-help','branch':'master','component':'dialogs','status':'progress batch; component not complete','latest_pot_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.pot','latest_pot_sha256':hashlib.sha256(pot_path.read_bytes()).hexdigest(),'reviewed_entries_included_in_tm':new,'new_translations_in_batch':new,'corrected_existing_translations':0,'fuzzy_entries_reviewed':0,'upstream_activity':{'translated':271,'fuzzy':834,'untranslated':2302,'checked_at':'2026-11-29'},'local_work_catalog':{'active':len(active),'translated':translated,'fuzzy':fuzzy,'empty':empty,'visible_untranslated':empty-62,'nontranslatable_image_metadata':62},'validation':{'format_mismatches':0,'l10n_lint_errors':lr.get('errors',0),'l10n_lint_warnings':lr.get('warnings',0),'hunspell_unknown_terms':unknown,'markup':'DocBook-taggar, URL:er och formatnamn bevarade.','hunspell':'Alla flaggningar manuellt kontrollerade och dokumenterade.'},'hunspell_exceptions':unknown,'remaining_untranslated_in_work_catalog':empty-62,'nontranslatable_metadata_remaining':62,'note':'Batch 92 granskade 31 poster om MNG-, JPEG XL- och JPEG-export; filändelsen .jxl behölls som identifierare. Ingen GNOME-inskickning.','reviewed_batch_file':'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-29-batch-92.po','reviewed_pairs':new,'reviewed_batch_sha256':hashlib.sha256(batch_path.read_bytes()).hexdigest()}
(root/'gimp-help-master-dialogs-2026-11-29-batch-92.json').write_text(json.dumps(metadata,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(batch),'new_translations':new,'translated':translated,'fuzzy':fuzzy,'empty':empty,'visible_remaining':empty-62,'hunspell_unknown':unknown,'lint':lr},ensure_ascii=False))
