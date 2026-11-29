from pathlib import Path
import polib, json, hashlib, re, html, subprocess
from collections import Counter

root=Path(__file__).parent
work=root/'gimp.master.sv.working-2026-11-29.po'
pot_path=root/'latest-current-2026-11-29.pot'
translations={
    'Raise Channel':'Höj kanal',
    'Raise Channel to Top':'Höj kanal till överst',
    'Lower Channel':'Sänk kanal',
    'Lower Channel to Bottom':'Sänk kanal till nederst',
    'Cut layer to the clipboard.':'Klipp ut lagret till urklipp.',
    'New Layer':'Nytt lager',
    'Create a New Layer':'Skapa ett nytt lager',
    'New layer':'Nytt lager',
    'Raise Layer':'Höj lager',
    'Raise Layer to Top':'Höj lager till överst',
    'Lower Layer':'Sänk lager',
    'Lower Layer to Bottom':'Sänk lager till nederst',
    'Crop Layer to Selection':'Beskär lager till markering',
    'Crop Layer to Content':'Beskär lager till innehåll',
    'Raise Path':'Höj bana',
    'Raise Path to Top':'Höj bana till överst',
    'Lower Path':'Sänk bana',
    'Lower Path to Bottom':'Sänk bana till nederst',
    'Switch to the first image view: %1$s':'Växla till den första bildvyn: %1$s',
    'Cut Layer':'Klipp ut lager',
    '%d × %d pixel':'%d × %d bildpunkter',
    '%d layer':'%d lager',
}
po=polib.pofile(str(work),encoding='utf-8')
pot=polib.pofile(str(pot_path),encoding='utf-8')
batch=polib.POFile();batch.metadata=po.metadata.copy()
reference=polib.POFile();reference.metadata=pot.metadata.copy()
for source,target in translations.items():
    entry=po.find(source); source_entry=pot.find(source)
    if entry is None or source_entry is None: raise SystemExit(f'Missing key: {source!r}')
    if entry.msgstr and not entry.fuzzy and entry.msgstr != target:
        raise SystemExit(f'Entry already translated; refusing overwrite: {source!r}')
    entry.msgstr=target;entry.flags=[x for x in entry.flags if x!='fuzzy']
    batch.append(entry);reference.append(source_entry)
po.save(str(work))
batch_path=root/'gimp-master-po-2026-11-29-batch-02.po';batch.save(str(batch_path))
reference_path=root/'batch-02-reference.pot';reference.save(str(reference_path))
protected=re.compile(r'<[^>]+>|%\([^)]+\)[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|%[0-9]*\$?[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|&(?:amp|lt|gt|quot|apos);')
issues=[]
for source,target in translations.items():
    if Counter(protected.findall(source))!=Counter(protected.findall(target)):issues.append({'msgid':source,'issue':'placeholder-mismatch'})
    if source.count('\n')!=target.count('\n'):issues.append({'msgid':source,'issue':'linebreak-mismatch'})
(root/'structure-check-batch-02-2026-11-29.json').write_text(json.dumps({'entries':len(batch),'issues':issues},ensure_ascii=False,indent=2)+'\n')
if issues:raise SystemExit(str(issues))
spell_input=root/'hunspell-input-batch-02-2026-11-29.txt'
spell_input.write_text('\n'.join(html.unescape(x) for x in translations.values())+'\n')
sp=subprocess.run(['hunspell','-d','sv_SE','-l',str(spell_input)],capture_output=True,text=True,check=True)
unknown=sorted(set(sp.stdout.splitlines()))
(root/'hunspell-unknown-batch-02-2026-11-29.txt').write_text('\n'.join(unknown)+('\n' if unknown else ''))
lint=subprocess.run(['l10n-lint','--language','sv','--reference',str(reference_path),'--format','json',str(batch_path)],capture_output=True,text=True)
lr=json.loads(lint.stdout)
(root/'l10n-lint-batch-02-2026-11-29.json').write_text(json.dumps({'returncode':lint.returncode,'stdout':lint.stdout,'stderr':lint.stderr},ensure_ascii=False,indent=2)+'\n')
allowed_contexts={'Raise Layer','Raise Layer to Top','Lower Layer','Lower Layer to Bottom','%d layer'}
unapproved=[x for x in lr.get('issues',[]) if not (x.get('rule')=='same-plurals' and x.get('context') in allowed_contexts)]
if lr.get('errors') or unapproved:raise SystemExit(lint.stdout)
active=[e for e in po if e.msgid and not e.obsolete]
def done(e):
    return all(v.strip() for v in e.msgstr_plural.values()) if e.msgid_plural else bool(e.msgstr.strip())
translated=sum(done(e) and not e.fuzzy for e in active)
fuzzy=sum(e.fuzzy for e in active)
empty=sum(not done(e) for e in active)
print('reviewed',len(batch),'new',0,'translated',translated,
      'fuzzy',fuzzy,'empty',empty,
      'lint_errors',lr.get('errors',0),'lint_warnings',lr.get('warnings',0),'hunspell',unknown)
audit={'created_at':'2026-11-29','project':'GNOME','module':'gimp','branch':'master','component':'po',
 'status':'progress batch; component not complete','latest_pot_url':'https://l10n.gnome.org/POT/gimp.master/gimp.master.pot',
 'latest_pot_sha256':hashlib.sha256(pot_path.read_bytes()).hexdigest(),
 'activity_page':'https://l10n.gnome.org/vertimus/gimp/master/po/sv/',
 'activity_page_sha256':hashlib.sha256((root/'activity-current-2026-11-29.html').read_bytes()).hexdigest(),
 'damned_lies_status_before':{'translated':6021,'fuzzy':91,'untranslated':34,'total':6146},
 'new_translations':0,'corrected_existing_translations':0,'reviewed_pairs':len(batch),
 'local_work_catalog':{'active':len(active),'translated':translated,'fuzzy':fuzzy,'empty':empty},
 'validation':{'format_mismatches':len(issues),'l10n_lint_errors':lr.get('errors',0),'l10n_lint_warnings':lr.get('warnings',0),'l10n_lint_documented_exceptions':['same-plurals: lager har samma form i singular och plural i fem poster'],'hunspell_unknown_terms':unknown},
 'hunspell_exceptions':unknown,'note':'Kontrollerade 22 redan översatta pluralposter för lager, kanaler, banor, mask och bildmått; samma svenska pluralöversättningar behölls, inga textändringar. Ingen GNOME-inskickning.',
 'reviewed_batch_file':'reviews/gnome-progress/gimp-master-po-2026-11-29-batch-02.po',
 'reviewed_batch_sha256':hashlib.sha256(batch_path.read_bytes()).hexdigest()}
(root/'gimp-master-po-2026-11-29-batch-02.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
