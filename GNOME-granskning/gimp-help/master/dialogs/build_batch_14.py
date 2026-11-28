from pathlib import Path
import polib, json, hashlib, re, html, subprocess, difflib
from collections import Counter
root=Path('GNOME-granskning/gimp-help/master/dialogs')
work=root/'gimp-help.master.dialogs.sv.working-2026-11-28.po'
translations={
'Network Access':'Nätverksåtkomst',
'Check for updates':'Sök efter uppdateringar',
'When this option is enabled, GIMP will regularly check at start-up if a new version is available. If there is, you will get an alert that you can update. Note that this option requires you to have an internet connection and for GIMP to be allowed access to the internet.':'När det här alternativet är aktiverat söker GIMP regelbundet efter en ny version vid start. Om det finns en ny version får du en avisering om att du kan uppdatera. Du behöver vara ansluten till internet och ha tillåtit GIMP att använda nätverket.',
'This options allows you to set the size of the thumbnails shown in the File Open dialog (and also saved for possible use by other programs). The options are <quote>No thumbnails</quote>, <quote>Normal (128x128)</quote>, and <quote>Large (256x256)</quote>.':'Här anger du storleken på miniatyrbilderna i dialogrutan Öppna fil. Storleken sparas också för eventuell användning i andra program. Välj <quote>Inga miniatyrbilder</quote>, <quote>Normal (128 × 128)</quote> eller <quote>Stor (256 × 256)</quote>.',
'Maximum filesize for thumbnailing':'Största filstorlek för miniatyrbilder',
'If an image file is larger than the specified maximum size, GIMP will not generate a thumbnail for it. This options allows you to prevent thumbnailing of extremely large image files from slowing GIMP to a crawl.':'Om en bildfil är större än den angivna gränsen skapar GIMP ingen miniatyrbild av den. På så sätt kan du förhindra att mycket stora bildfiler gör GIMP extremt långsamt när miniatyrbilder skapas.',
'Keep record of used files in the Recent Documents list':'Spara en lista över använda filer i Senaste dokument',
}
p=polib.pofile(str(work)); selected=[]
for m,t in translations.items():
 e=p.find(m)
 if not e: raise SystemExit('Missing from current catalog: '+m[:60])
 if e.msgstr and not e.fuzzy: raise SystemExit('Already translated: '+m[:60])
 e.msgstr=t; e.flags=[f for f in e.flags if f!='fuzzy']; selected.append(m)
p.save(str(work))
# batch entries and POT references
b=polib.POFile(); b.metadata=p.metadata.copy(); pot=polib.pofile(str(root/'latest-confirmed-2026-11-28.pot')); r=polib.POFile(); r.metadata=pot.metadata.copy()
for m in translations:
 b.append(p.find(m)); src=pot.find(m)
 if src is None: raise SystemExit('Not present in current POT: '+m[:50])
 r.append(src)
bpath=root/'gimp-help-master-dialogs-2026-11-28-batch-14.po'; b.save(str(bpath)); r.save(str(root/'batch-14-reference.pot'))
# Strict protected-token check
pat=re.compile(r'<[^>]+>|%\([^)]+\)[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|%[0-9]*\$?[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|&(?:amp|lt|gt|quot|apos);')
bad=[]
for m,t in translations.items():
 if Counter(pat.findall(m)) != Counter(pat.findall(t)): bad.append(m)
(root/'structure-check-batch-14-2026-11-28.json').write_text(json.dumps({'entries':len(translations),'mismatches':bad},ensure_ascii=False,indent=2)+'\n')
if bad: raise SystemExit('protected format mismatch')
plain=[html.unescape(re.sub(r'<[^>]+>',' ',e.msgstr)) for e in b]
hin=root/'hunspell-input-batch-14-2026-11-28.txt'; hin.write_text('\n'.join(plain)+'\n')
h=subprocess.run(['hunspell','-d','sv_SE','-l',str(hin)],capture_output=True,text=True)
(root/'hunspell-unknown-batch-14-2026-11-28.txt').write_text(h.stdout)
l=subprocess.run(['l10n-lint','--language','sv','--reference',str(root/'batch-14-reference.pot'),'--format','json',str(bpath)],capture_output=True,text=True)
(root/'l10n-lint-batch-14-2026-11-28.json').write_text(json.dumps({'returncode':l.returncode,'stdout':l.stdout,'stderr':l.stderr},ensure_ascii=False,indent=2)+'\n')
active=[e for e in p if e.msgid and not e.obsolete]; tr=sum(bool(e.msgstr) and not e.fuzzy for e in active); fu=sum(e.fuzzy for e in active); emp=sum(not e.msgstr for e in active)
meta={'created_at':'2026-11-28','project':'GNOME','module':'gimp-help','branch':'master','component':'dialogs','status':'progress batch; component not complete','latest_pot_sha256':hashlib.sha256((root/'latest-confirmed-2026-11-28.pot').read_bytes()).hexdigest(),'reviewed_entries_included_in_tm':len(b),'new_translations_in_batch':len(translations),'fuzzy_entries_reviewed':0,'corrected_existing_translations':0,'upstream_activity':{'translated':271,'fuzzy':834,'untranslated':2302},'local_work_catalog':{'active':len(active),'translated':tr,'fuzzy':fu,'untranslated':emp,'visible_untranslated':emp-62,'nontranslatable_untranslated_image_metadata':62},'validation':{'format_mismatches':0,'l10n_lint_errors':json.loads(l.stdout).get('errors',0),'l10n_lint_warnings':json.loads(l.stdout).get('warnings',0),'hunspell_unknown_terms':len(set(h.stdout.splitlines())),'hunspell_exceptions':[]},'remaining_untranslated_in_work_catalog':emp-62,'nontranslatable_metadata_remaining':62,'reviewed_pairs':len(b),'reviewed_batch_file':'GNOME-granskning/gimp-help/master/dialogs/gimp-help-master-dialogs-2026-11-28-batch-14.po','note':'Batch 14 fyllde sju tomma strängar om nätverksåtkomst och miniatyrbilder. Inget har skickats till GNOME.'}
(root/'gimp-help-master-dialogs-2026-11-28-batch-14.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
(root/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-28.po').write_text(work.read_text())
orig=(root/'upstream-current-2026-11-28.sv.po').read_text().splitlines(True); new=work.read_text().splitlines(True)
(root/'progress.diff').write_text(''.join(difflib.unified_diff(orig,new,fromfile='GNOME aktuell 2026-11-28',tofile='sv granskad 2026-11-28')))
(root/'stats-current-2026-11-28.json').write_text(json.dumps({'active':len(active),'translated':tr,'fuzzy':fu,'untranslated':emp,'visible_untranslated':emp-62,'nontranslatable_image_metadata':62,'latest_pot_sha256':meta['latest_pot_sha256']},ensure_ascii=False,indent=2)+'\n')
print('entries',len(b),'stats',tr,fu,emp,emp-62,'lint',l.returncode,'hunspell',h.stdout)
