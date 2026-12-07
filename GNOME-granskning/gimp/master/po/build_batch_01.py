from pathlib import Path
import polib, json, hashlib, re, html, subprocess
from collections import Counter

root = Path(__file__).parent
work = root / 'gimp.master.sv.working-2026-11-29.po'
pot_path = root / 'latest-current-2026-11-29.pot'
translations = {
    'This filter only works on color layers, not grayscale items':
        'Det här filtret fungerar bara på färglager, inte på gråskalebilder',
    'This filter only works on color layers, not channels':
        'Det här filtret fungerar bara på färglager, inte på kanaler',
    'This filter only works on items with transparency.\nAdd an alpha channel first':
        'Det här filtret fungerar bara på objekt med genomskinlighet.\nLägg först till en alfakanal',
    'This filter only works on layers with transparency':
        'Det här filtret fungerar bara på lager med genomskinlighet',
    'FG to BG (HSV Counter-Clockwise)':
        'FG till BG (HSV, nyans moturs)',
    'FG to BG (HSV Clockwise Hue)':
        'FG till BG (HSV, nyans medurs)',
}
corrected = {
    'FG to BG (HSV Counter-Clockwise)',
    'FG to BG (HSV Clockwise Hue)',
}

po = polib.pofile(str(work), encoding='utf-8')
pot = polib.pofile(str(pot_path), encoding='utf-8')
batch = polib.POFile(); batch.metadata = po.metadata.copy()
reference = polib.POFile(); reference.metadata = pot.metadata.copy()
for source, target in translations.items():
    entry = po.find(source); source_entry = pot.find(source)
    if entry is None or source_entry is None:
        raise SystemExit(f'Missing from work PO or current POT: {source!r}')
    if entry.msgstr and not entry.fuzzy and source not in corrected and entry.msgstr != target:
        raise SystemExit(f'Entry is already translated; refusing overwrite: {source!r}')
    entry.msgstr = target
    entry.flags = [flag for flag in entry.flags if flag != 'fuzzy']
    batch.append(entry); reference.append(source_entry)
po.metadata['Last-Translator'] = 'Daniel Nylander <gnome@danielnylander.se>'
po.metadata['PO-Revision-Date'] = '2026-11-29 00:00+0100'
po.save(str(work))
batch_path = root / 'gimp-master-po-2026-11-29-batch-01.po'
batch.save(str(batch_path))
reference_path = root / 'batch-01-reference.pot'
reference.save(str(reference_path))

protected = re.compile(r'<[^>]+>|%\([^)]+\)[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|%[0-9]*\$?[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|&(?:amp|lt|gt|quot|apos);')
issues = []
for source, target in translations.items():
    src=po.find(source).msgid
    if Counter(protected.findall(src)) != Counter(protected.findall(target)):
        issues.append({'msgid':source,'issue':'placeholder-or-markup-mismatch'})
    if src.count('\n') != target.count('\n'):
        issues.append({'msgid':source,'issue':'linebreak-count-mismatch'})
(root / 'structure-check-batch-01-2026-11-29.json').write_text(
    json.dumps({'entries':len(batch),'issues':issues},ensure_ascii=False,indent=2)+'\n')
if issues: raise SystemExit(f'Structure mismatch: {issues!r}')

spell_input=root/'hunspell-input-batch-01-2026-11-29.txt'
spell_input.write_text('\n'.join(html.unescape(t) for t in translations.values())+'\n')
spell=subprocess.run(['hunspell','-d','sv_SE','-l',str(spell_input)],capture_output=True,text=True,check=True)
unknown=sorted(set(spell.stdout.splitlines()))
(root/'hunspell-unknown-batch-01-2026-11-29.txt').write_text('\n'.join(unknown)+('\n' if unknown else ''))
lint=subprocess.run(['l10n-lint','--language','sv','--reference',str(reference_path),'--format','json',str(batch_path)],capture_output=True,text=True)
lint_result=json.loads(lint.stdout)
(root/'l10n-lint-batch-01-2026-11-29.json').write_text(json.dumps({'returncode':lint.returncode,'stdout':lint.stdout,'stderr':lint.stderr},ensure_ascii=False,indent=2)+'\n')
if lint.returncode or lint_result.get('errors') or lint_result.get('warnings'): raise SystemExit(lint.stdout)
active=[e for e in po if e.msgid and not e.obsolete]
def done(e):
    return all(v.strip() for v in e.msgstr_plural.values()) if e.msgid_plural else bool(e.msgstr.strip())
translated=sum(done(e) and not e.fuzzy for e in active)
fuzzy=sum(e.fuzzy for e in active)
empty=sum(not done(e) for e in active)
print('reviewed',len(batch),'new',len(set(translations)-corrected),'corrected',len(corrected),
      'translated',translated,'fuzzy',fuzzy,'empty',empty,
      'lint_errors',lint_result.get('errors',0),'lint_warnings',lint_result.get('warnings',0),
      'hunspell',unknown)
audit={
 'created_at':'2026-11-29','project':'GNOME','module':'gimp','branch':'master','component':'po',
 'status':'progress batch; component not complete',
 'latest_pot_url':'https://l10n.gnome.org/POT/gimp.master/gimp.master.pot',
 'latest_pot_sha256':hashlib.sha256(pot_path.read_bytes()).hexdigest(),
 'activity_page':'https://l10n.gnome.org/vertimus/gimp/master/po/sv/',
 'activity_page_sha256':hashlib.sha256((root/'activity-current-2026-11-29.html').read_bytes()).hexdigest(),
 'damned_lies_status_before':{'translated':6021,'fuzzy':91,'untranslated':34,'total':6146},
 'new_translations':4,'corrected_existing_translations':2,'reviewed_pairs':6,
 'local_work_catalog':{'active':len(active),'translated':translated,'fuzzy':fuzzy,'empty':empty},
 'validation':{'format_mismatches':len(issues),'l10n_lint_errors':lint_result.get('errors',0),
               'l10n_lint_warnings':lint_result.get('warnings',0),'hunspell_unknown_terms':unknown},
 'hunspell_exceptions':unknown,
 'note':'Fyllde fyra filtermeddelanden från senaste POT och rättade HSV i två GIMP-gradientnamn; ingen GNOME-inskickning.',
 'reviewed_batch_file':'reviews/gnome-progress/gimp-master-po-2026-11-29-batch-01.po',
 'reviewed_batch_sha256':hashlib.sha256(batch_path.read_bytes()).hexdigest()
}
(root/'gimp-master-po-2026-11-29-batch-01.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
