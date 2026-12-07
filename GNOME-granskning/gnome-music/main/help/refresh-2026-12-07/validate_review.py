import collections, html, json, re, subprocess
from pathlib import Path
import polib

root = Path(__file__).parent
pot = polib.pofile(str(root / 'latest.pot'))
po = polib.pofile(str(root / 'reviewed.sv.po'))
original_po = polib.pofile(str(root / 'original.sv.po'))
previous_po = polib.pofile(str(root / 'previously-reviewed.sv.po'))
source = {(e.msgctxt, e.msgid): e for e in pot if e.msgid and not e.obsolete}
target = {(e.msgctxt, e.msgid): e for e in po if e.msgid and not e.obsolete}
original = {(e.msgctxt, e.msgid): e for e in original_po if e.msgid and not e.obsolete}
previous = {(e.msgctxt, e.msgid): e for e in previous_po if e.msgid and not e.obsolete}
issues = []
if set(source) != set(target):
    issues.append({'check':'source_keys','missing':sorted(set(source)-set(target))[:10],'extra':sorted(set(target)-set(source))[:10]})
active = [e for e in po if e.msgid and not e.obsolete]
fuzzy = [e.msgid for e in active if 'fuzzy' in e.flags]
untranslated = [e.msgid for e in active if not e.msgstr]
if fuzzy: issues.append({'check':'fuzzy','count':len(fuzzy)})
if untranslated: issues.append({'check':'untranslated','count':len(untranslated)})

markup = re.compile(r'<[^>]+>')
placeholder = re.compile(r'%(?:\([^)]+\))?[#0 +\-]*(?:\d+|\*)?(?:\.(?:\d+|\*))?[hlLzjt]*[diouxXeEfFgGcrsa%]|\{[^{}]*\}')
for key, src in source.items():
    dst = target.get(key)
    if not dst: continue
    if src.msgid != 'translator-credits' and collections.Counter(markup.findall(src.msgid)) != collections.Counter(markup.findall(dst.msgstr)):
        issues.append({'check':'markup','msgid':src.msgid,'source':markup.findall(src.msgid),'target':markup.findall(dst.msgstr)})
    if src.msgid != 'translator-credits' and collections.Counter(placeholder.findall(src.msgid)) != collections.Counter(placeholder.findall(dst.msgstr)):
        issues.append({'check':'placeholders','msgid':src.msgid,'source':placeholder.findall(src.msgid),'target':placeholder.findall(dst.msgstr)})
    if src.msgid != 'translator-credits' and src.msgid.count('\n') != dst.msgstr.count('\n'):
        issues.append({'check':'linebreaks','msgid':src.msgid,'source_count':src.msgid.count('\n'),'target_count':dst.msgstr.count('\n')})

spell_lines=[]
for e in active:
    if e.msgid in ('Muskan Kumari','2026'):
        continue
    text=html.unescape(e.msgstr)
    text=markup.sub(' ',text)
    text=re.sub(r'https?://\S+',' ',text)
    spell_lines.append(text)
(root/'hunspell-input.txt').write_text('\n'.join(spell_lines)+'\n',encoding='utf-8')
proc=subprocess.run(['hunspell','-d','sv_SE','-l'],input='\n'.join(spell_lines)+'\n',text=True,capture_output=True,check=True)
unknown=collections.Counter(w.strip() for w in proc.stdout.splitlines() if w.strip())
(root/'hunspell-unknown.txt').write_text(''.join(f'{n:>4} {w}\n' for w,n in unknown.most_common()),encoding='utf-8')

completed=subprocess.run(['msgcmp','--use-fuzzy',str(root/'reviewed.sv.po'),str(root/'latest.pot')],text=True,capture_output=True)
if completed.returncode: issues.append({'check':'msgcmp','stderr':completed.stderr})
compiled=subprocess.run(['msgfmt','--check','--check-format','-o','/dev/null',str(root/'reviewed.sv.po')],text=True,capture_output=True)
if compiled.returncode: issues.append({'check':'msgfmt','stderr':compiled.stderr})
lint=json.loads((root/'l10n-lint.json').read_text(encoding='utf-8'))
changed_api=sum(1 for k,d in target.items() if k in original and (d.msgstr!=original[k].msgstr or ('fuzzy' in d.flags)!=('fuzzy' in original[k].flags)))
new_keys=set(source)-set(previous)
corrected=sum(1 for k,d in target.items() if k in previous and k in original and 'fuzzy' in original[k].flags and d.msgstr!=original[k].msgstr)
restored_metadata=sum(1 for name in ('Muskan Kumari','2026') if (None,name) in target and (None,name) in original and not original[(None,name)].msgstr and target[(None,name)].msgstr==name)
result={
 'active_entries':len(active),
 'translated':sum(bool(e.msgstr) and 'fuzzy' not in e.flags for e in active),
 'fuzzy':len(fuzzy),
 'untranslated':len(untranslated),
 'changed_vs_current_api_entries':changed_api,
 'new_translations_since_previous_review':sum(bool(target[k].msgstr) for k in new_keys),
 'corrected_existing_translations':corrected,
 'nontranslatable_metadata_restored':restored_metadata,
 'reused_previous_review_entries':sum(1 for k,d in target.items() if k in previous and d.msgstr==previous[k].msgstr),
 'source_keys_added_since_previous_review':len(set(source)-set(previous)),
 'source_keys_removed_since_previous_review':len(set(previous)-set(source)),
 'msgcmp':'passed' if completed.returncode==0 else 'failed',
 'msgfmt_check_and_format':'passed' if compiled.returncode==0 else 'failed',
 'l10n_lint':{'errors':lint['errors'],'warnings':lint['warnings'],'info':sum(i.get('severity')=='info' for i in lint.get('issues',[]))},
 'hunspell_sv_SE':{'unknown_unique':len(unknown),'unknown_occurrences':sum(unknown.values()),'output':'hunspell-unknown.txt'},
 'structure_issues':issues,
}
(root/'validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,ensure_ascii=False,indent=2))
if issues or completed.returncode or compiled.returncode or lint['errors']:
    raise SystemExit(1)
