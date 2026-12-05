import json, subprocess, hashlib
from pathlib import Path
import polib

root = Path(__file__).parent
catalogs = [
    ('main','po','gnome-text-editor.main.sv.reviewed.po','live-check-2026-12-05.pot'),
    ('main','help','gnome-text-editor-help.main.sv.reviewed.po','live-check-2026-12-05.pot'),
    ('gnome-51','po','gnome-text-editor.gnome-51.sv.reviewed.po','live-check-2026-12-05.pot'),
    ('gnome-51','help','gnome-text-editor-help.gnome-51.sv.reviewed.po','live-check-2026-12-05.pot'),
]
results=[]
for branch,domain,po_name,pot_name in catalogs:
    d=root/branch/domain
    po=d/po_name; pot=d/pot_name
    review=polib.pofile(str(po)); latest=polib.pofile(str(pot))
    r={'branch':branch,'domain':domain,'po':po.name,'pot':pot.name,'entries':len(review),'pot_entries':len(latest),
       'translated':sum(bool(e.msgstr or any(e.msgstr_plural.values())) for e in review if not e.obsolete),
       'fuzzy':sum('fuzzy' in e.flags for e in review if not e.obsolete),
       'untranslated':sum(not e.msgstr and not any(e.msgstr_plural.values()) for e in review if not e.obsolete),
       'po_sha256':hashlib.sha256(po.read_bytes()).hexdigest(),'pot_sha256':hashlib.sha256(pot.read_bytes()).hexdigest()}
    cmp=subprocess.run(['msgcmp','--use-fuzzy',str(po),str(pot)],text=True,capture_output=True)
    (d/'msgcmp-2026-12-05.txt').write_text(cmp.stdout+cmp.stderr)
    r['msgcmp']={'returncode':cmp.returncode,'output':cmp.stdout+cmp.stderr}
    fmt=subprocess.run(['msgfmt','--check','--check-format','-o','/dev/null',str(po)],text=True,capture_output=True)
    (d/'msgfmt-2026-12-05.txt').write_text(fmt.stdout+fmt.stderr)
    r['msgfmt_check_format']={'returncode':fmt.returncode,'output':fmt.stdout+fmt.stderr}
    lint_path=d/'l10n-lint-2026-12-05.json'
    lint=subprocess.run(['l10n-lint','--language','sv','--reference',str(pot),'--format','json','--output',str(lint_path),str(po)],text=True,capture_output=True)
    lint_report=json.loads(lint_path.read_text())
    severities={}
    for issue in lint_report.get('issues',[]):
        severities[issue['severity']]=severities.get(issue['severity'],0)+1
    r['l10n_lint']={'returncode':lint.returncode,'errors':lint_report.get('errors',0),'warnings':lint_report.get('warnings',0),'severity_counts':severities,'stdout':lint.stdout,'stderr':lint.stderr,'report':lint_path.name}
    # Reuse the reviewed, sanitized target-text extraction: it removes PO
    # markup/accelerator fragments and technical placeholders before Hunspell.
    spell_input=d/'hunspell-input-final-2026-12-04.txt'
    spell=subprocess.run(['hunspell','-d','sv_SE','-l','-i','UTF-8'],input=spell_input.read_text(),text=True,capture_output=True)
    unknown=sorted(set(x.strip() for x in spell.stdout.splitlines() if x.strip()))
    unknown_file=d/'hunspell-unknown-2026-12-05.txt'; unknown_file.write_text('\n'.join(unknown)+('\n' if unknown else ''))
    r['hunspell_sv_SE']={'returncode':spell.returncode,'dictionary':'sv_SE','input':spell_input.name,'unknown_unique':len(unknown),'unknown_file':unknown_file.name,'unknown':unknown}
    results.append(r)
(root/'REVALIDATION-2026-12-05.json').write_text(json.dumps({'module':'gnome-text-editor','checked_on':'2026-12-05','catalogs':results},ensure_ascii=False,indent=2)+'\n')
for r in results:
    print(r['branch'],r['domain'],f"{r['translated']}/{r['fuzzy']}/{r['untranslated']}",
          'msgcmp='+str(r['msgcmp']['returncode']),'msgfmt='+str(r['msgfmt_check_format']['returncode']),
          'lint='+str(r['l10n_lint']['returncode']),'hunspell_unique='+str(r['hunspell_sv_SE']['unknown_unique']))
