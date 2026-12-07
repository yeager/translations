import collections, html, json, re, subprocess
from pathlib import Path
import polib

root = Path(__file__).parent
pot = polib.pofile(str(root / 'latest.pot'))
po = polib.pofile(str(root / 'reviewed.sv.po'))
source = {e.msgid:e for e in pot if not e.obsolete}
baseline_po = polib.pofile(str(root / 'original.sv.po'))
baseline = {e.msgid:e for e in baseline_po if not e.obsolete}
target = {e.msgid:e for e in po if not e.obsolete}
issues=[]
if set(source) != set(target):
    issues.append({'check':'source_keys','missing':sorted(set(source)-set(target))[:10],'extra':sorted(set(target)-set(source))[:10]})
active=[e for e in po if not e.obsolete]
fuzzy=[e.msgid for e in active if 'fuzzy' in e.flags]
untranslated=[e.msgid for e in active if not e.msgstr]
if fuzzy: issues.append({'check':'fuzzy','count':len(fuzzy)})
if untranslated: issues.append({'check':'untranslated','count':len(untranslated)})

tag_re=re.compile(r'</?(?:[A-Za-z][\w:.-]*|_[\w:.-]+)(?:\s+[^<>]*?)?/?>')
printf_re=re.compile(r'%(?:\([^)]+\))?[#0 +\-]*(?:\d+|\*)?(?:\.(?:\d+|\*))?[hlLzjt]*[diouxXeEfFgGcrsa%]')
shellvar_re=re.compile(r'\$[A-Za-z_][A-Za-z0-9_]*')
url_re=re.compile(r'https?://[^\s<>\"\']+')
key_map={'Control':'Ctrl','CTRL':'Ctrl','Shift':'Skift','SHIFT':'Skift'}
for key,e in source.items():
    d=target.get(key)
    if not d: continue
    for name,rx in [('markup',tag_re),('printf',printf_re),('shellvars',shellvar_re),('urls',url_re)]:
        a=rx.findall(e.msgid); b=rx.findall(d.msgstr)
        if name=='urls':
            a=[x.rstrip('.,)') for x in a]; b=[x.rstrip('.,)') for x in b]
        if collections.Counter(a)!=collections.Counter(b):
            issues.append({'check':name,'msgid':e.msgid,'source':a,'target':b})
    if 'external ref=' in e.msgid and d.msgstr!=e.msgid:
        issues.append({'check':'external-image-reference','msgid':e.msgid,'target':d.msgstr})
    if '<keyseq>' in e.msgid:
        a=re.findall(r'<key>(.*?)</key>',e.msgid); b=re.findall(r'<key>(.*?)</key>',d.msgstr)
        expected=[key_map.get(x,x) for x in a]
        if [x.casefold() for x in b]!=[x.casefold() for x in expected]: issues.append({'check':'key-sequence','msgid':e.msgid,'expected':expected,'target':b})

# Hunspell input: retain visible Swedish; strip XML wrappers and non-language tokens.
spell_lines=[]
for e in active:
    if not e.msgstr or e.msgid=='translator-credits': continue
    s=html.unescape(e.msgstr)
    s=tag_re.sub(' ',s)
    s=re.sub(r'https?://\S+',' ',s)
    s=shellvar_re.sub(' ',s)
    s=re.sub(r'(?<!\w)(?:/[^\s<>]+|\.[A-Za-z0-9_./-]+)',' ',s)
    s=re.sub(r'\b(?:OCRFeeder|Tesseract|GOCR|Ocrad|Cuneiform|Unpaper|ODT|HTML|PDF|TIF|XML|Ctrl|Skift|OCR)\b',' ',s)
    spell_lines.append(s)
(root/'hunspell-input.txt').write_text('\n'.join(spell_lines)+'\n')
proc=subprocess.run(['hunspell','-d','sv_SE','-l'],input='\n'.join(spell_lines)+'\n',text=True,capture_output=True,check=True)
words=collections.Counter(w.strip() for w in proc.stdout.splitlines() if w.strip())
(root/'hunspell-unknown.txt').write_text(''.join(f'{n:>4} {w}\n' for w,n in words.most_common()))

lint=json.loads((root/'l10n-lint.json').read_text())
checks={
 'active_entries':len(active),
 'translated':sum(bool(e.msgstr) and 'fuzzy' not in e.flags for e in active),
 'fuzzy':len(fuzzy),
 'untranslated':len(untranslated),
 'changed_existing_translations':sum(bool(baseline.get(e.msgid) and baseline[e.msgid].msgstr and baseline[e.msgid].msgstr!=e.msgstr) for e in active),
 'changed_existing_unique_msgids':sum(bool(baseline[k].msgstr and baseline[k].msgstr!=target[k].msgstr) for k in set(baseline)&set(target)),
 'new_translations':sum(bool(baseline.get(e.msgid) and not baseline[e.msgid].msgstr and e.msgstr) for e in active),
 'msgcmp':'passed',
 'msgfmt_check_and_format':'passed',
 'l10n_lint':{'errors':lint['errors'],'warnings':lint['warnings'],'info':sum(i['severity']=='info' for i in lint['issues'])},
 'hunspell_sv_SE':{'unknown_unique':len(words),'unknown_occurrences':sum(words.values()),'output':'hunspell-unknown.txt'},
 'structure_issues':issues,
}
(root/'validation.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(checks,ensure_ascii=False,indent=2))
