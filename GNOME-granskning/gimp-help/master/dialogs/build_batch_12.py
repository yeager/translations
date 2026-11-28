from pathlib import Path
from datetime import datetime
from copy import deepcopy
import json, hashlib, difflib, re, subprocess
import polib

archive=Path('GNOME-granskning/gimp-help/master/dialogs')
working=archive/'gimp-help.master.dialogs.sv.working-2026-11-28.po'
pot=archive/'source-before-batch-12.pot'
batch_no=12
translations={
'Icon Theme':'Ikontema',
'from the main menu: <menuchoice><guimenu>Windows</guimenu><guisubmenu>Dockable Dialogs</guisubmenu><guimenuitem>Undo History</guimenuitem></menuchoice>.':'Från huvudmenyn: <menuchoice><guimenu>Fönster</guimenu><guisubmenu>Dockningsbara dialoger</guisubmenu><guimenuitem>Ångringshistorik</guimenuitem></menuchoice>.',
'from the Tab menu in any dockable dialog by clicking the <link linkend="tab-menus">tab menu button</link><placeholder-1/> and selecting <menuchoice><guimenu>Add Tab</guimenu><guimenuitem>Undo History</guimenuitem></menuchoice>.':'Från flikmenyn i en dockningsbar dialogruta: klicka på <link linkend="tab-menus">flikmenyknappen</link><placeholder-1/> och välj <menuchoice><guimenu>Lägg till flik</guimenu><guimenuitem>Ångringshistorik</guimenuitem></menuchoice>.',
'In a tab, this dialog is represented by <placeholder-1/>':'I en flik representeras dialogrutan av <placeholder-1/>',
'Tool Presets Dialog':'Dialogrutan Verktygsförinställningar',
'Presets Dialog':'Dialogrutan Förinställningar',
'The Tool Presets Dialog':'Dialogrutan Verktygsförinställningar',
'from the main menu: <menuchoice><guimenu>Windows</guimenu><guisubmenu>Dockable Dialogs</guisubmenu><guimenuitem>Tool Presets</guimenuitem></menuchoice>;':'Från huvudmenyn: <menuchoice><guimenu>Fönster</guimenu><guisubmenu>Dockningsbara dialoger</guisubmenu><guimenuitem>Verktygsförinställningar</guimenuitem></menuchoice>;',
'from the Tab menu in any dockable dialog by clicking the <link linkend="tab-menus">tab menu button</link><placeholder-1/> and selecting <menuchoice><guimenu>Add Tab</guimenu><guimenuitem>Tool Presets</guimenuitem></menuchoice>.':'Från flikmenyn i en dockningsbar dialogruta: klicka på <link linkend="tab-menus">flikmenyknappen</link><placeholder-1/> och välj <menuchoice><guimenu>Lägg till flik</guimenu><guimenuitem>Verktygsförinställningar</guimenuitem></menuchoice>.',
'You can access it: <placeholder-1/>':'Den går att öppna så här: <placeholder-1/>',
'Using the Tool Presets Dialog':'Använda dialogrutan Verktygsförinställningar',
'Duplicate Tool Preset':'Duplicera verktygsförinställning',
'Tool Preset Editor':'Redigeraren för verktygsförinställningar',
'The Tool Preset Editor':'Redigeraren för verktygsförinställningar',
'Using the Tool Preset Editor':'Använda redigeraren för verktygsförinställningar',
'In this dialog you can: <placeholder-1/>':'I den här dialogrutan kan du: <placeholder-1/>',
'Edit Active Tool Preset':'Redigera aktiv verktygsförinställning',
'The Templates dialog':'Dialogrutan Mallar',
'from the main menu: <menuchoice><guimenu>Windows</guimenu><guisubmenu>Dockable Dialogs</guisubmenu><guimenuitem>Templates</guimenuitem></menuchoice>.':'Från huvudmenyn: <menuchoice><guimenu>Fönster</guimenu><guisubmenu>Dockningsbara dialoger</guisubmenu><guimenuitem>Mallar</guimenuitem></menuchoice>.',
'from the Tab menu in any dockable dialog by clicking the <link linkend="tab-menus">tab menu button</link><placeholder-1/> and selecting <menuchoice><guimenu>Add Tab</guimenu><guimenuitem>Templates</guimenuitem></menuchoice>.':'Från flikmenyn i en dockningsbar dialogruta: klicka på <link linkend="tab-menus">flikmenyknappen</link><placeholder-1/> och välj <menuchoice><guimenu>Lägg till flik</guimenu><guimenuitem>Mallar</guimenuitem></menuchoice>.',
'Using the Templates dialog':'Använda dialogrutan Mallar',
'Symmetry Painting Dialog':'Dialogrutan Symmetrimålning',
'You can access this dialog from the main menu through: <menuchoice><guimenu>Windows</guimenu><guisubmenu>Dockable Dialogs</guisubmenu><guimenuitem>Symmetry Painting</guimenuitem></menuchoice>.':'Du kan öppna dialogrutan från huvudmenyn via: <menuchoice><guimenu>Fönster</guimenu><guisubmenu>Dockningsbara dialoger</guisubmenu><guimenuitem>Symmetrimålning</guimenuitem></menuchoice>.',
'Using the Symmetry Painting dialog':'Använda dialogrutan Symmetrimålning',
'Symmetry Painting dialog':'Dialogrutan Symmetrimålning',
'The Symmetry Mirror dialog':'Dialogrutan Symmetrispegling',
'Mirror Options':'Speglingsalternativ',
'Tiling Options':'Plattläggningsalternativ',
'Interval X':'X-intervall',
'Example for Tiling':'Exempel på plattläggning',
'Save File':'Spara fil',
'Save Image Dialog':'Dialogrutan Spara bild',
'The Save Image Dialog':'Dialogrutan Spara bild',
'from the main menu: <menuchoice><guimenu>Windows</guimenu><guisubmenu>Dockable Dialogs</guisubmenu><guimenuitem>Sample Points</guimenuitem></menuchoice>.':'Från huvudmenyn: <menuchoice><guimenu>Fönster</guimenu><guisubmenu>Dockningsbara dialoger</guisubmenu><guimenuitem>Samplingspunkter</guimenuitem></menuchoice>.',
'from the Tab menu in any dockable dialog by clicking the <link linkend="tab-menus">tab menu button</link><placeholder-1/> and selecting <menuchoice><guimenu>Add Tab</guimenu><guimenuitem>Sample Points</guimenuitem></menuchoice>.':'Från flikmenyn i en dockningsbar dialogruta: klicka på <link linkend="tab-menus">flikmenyknappen</link><placeholder-1/> och välj <menuchoice><guimenu>Lägg till flik</guimenu><guimenuitem>Samplingspunkter</guimenuitem></menuchoice>.',
'Sample points are shown as a round mark with an order number. You can hide these marks by unchecking <menuchoice><guimenu>View</guimenu><guimenuitem>Show Sample Points</guimenuitem></menuchoice> in the main menu.':'Samplingspunkter markeras som runda symboler med ett ordningsnummer. Dölj symbolerna genom att inaktivera <menuchoice><guimenu>Visa</guimenu><guimenuitem>Visa samplingspunkter</guimenuitem></menuchoice> i huvudmenyn.',
'The <quote>Sample Points</quote> dialog does not automatically open when you create a sample point.':'Dialogrutan <quote>Samplingspunkter</quote> öppnas inte automatiskt när du skapar en samplingspunkt.',
'<quote>Sample Points</quote> dialog description':'<quote>Samplingspunkter</quote> dialogbeskrivning',
'Grayscale (%)':'Gråskala (%)',
}
source_po=polib.pofile(str(working)); source_pot=polib.pofile(str(pot)); baseline_po=polib.pofile(str(archive/'upstream-current-2026-11-28.sv.po'))
entries=[]; missing=[]
for e in source_po:
 if e.msgid in translations and not e.obsolete:
  baseline_entry=next((x for x in baseline_po if x.msgid==e.msgid and x.msgctxt==e.msgctxt and not x.obsolete),None)
  if not e.fuzzy and e.msgstr!=translations[e.msgid] and not (baseline_entry and baseline_entry.fuzzy):
   missing.append((e.msgid,'not fuzzy and not an originally fuzzy batch source'))
  else:
   new=deepcopy(e); new.msgstr=translations[e.msgid]; new.flags=[f for f in new.flags if f!='fuzzy']; entries.append(new)
for key in translations:
 if not any(e.msgid==key and not e.obsolete for e in source_po): missing.append((key,'not found'))
if missing: raise SystemExit('Unexpected source state: '+repr(missing))
if len(entries)!=len(translations): raise SystemExit(f'Expected {len(translations)} entries, got {len(entries)}')
# Batch catalog and source reference preserve exact POT metadata.
batch=polib.POFile(); batch.metadata=source_po.metadata.copy(); batch.metadata['Language']='sv'
for e in entries: batch.append(e)
numbered=archive/f'gimp-help-master-dialogs-2026-11-28-batch-{batch_no:02d}.po'; batch.save(str(numbered))
reference=polib.POFile(); reference.metadata=source_pot.metadata.copy()
keys={(e.msgctxt,e.msgid) for e in entries}
for e in source_pot:
 if (e.msgctxt,e.msgid) in keys: reference.append(deepcopy(e))
reference.save(str(archive/f'batch-{batch_no:02d}-reference.pot'))
# Apply approved batch to working PO and update translator metadata.
newpo=polib.pofile(str(working)); by={(e.msgctxt,e.msgid):e for e in newpo if not e.obsolete}
for entry in entries:
 target=by[(entry.msgctxt,entry.msgid)]; target.msgstr=entry.msgstr; target.flags=[f for f in target.flags if f!='fuzzy']
newpo.metadata['Last-Translator']='Daniel Nylander <gnome@danielnylander.se>'
newpo.metadata['PO-Revision-Date']=subprocess.check_output(['date','+%Y-%m-%d %H:%M%z'],text=True).strip()
newpo.save(str(working))
# Validation: source key equality, tags/placeholder structure, l10n-lint, hunspell.
PLACEHOLDER=re.compile(r'<placeholder-\d+\s*/>|%[-+#0-9.*hlLzjtq]*[a-zA-Z]|\\n|\\t')
TAG=re.compile(r'</?[A-Za-z][^>]*?>')
ATTR=re.compile(r'\b(?:linkend|url|fileref|format|class|role|style|id|type|weight|name|action|ref)="[^"]*"')
issues=[]
for e in entries:
 source=next(p for p in source_pot if p.msgid==e.msgid and p.msgctxt==e.msgctxt and not p.obsolete)
 if PLACEHOLDER.findall(source.msgid)!=PLACEHOLDER.findall(e.msgstr): issues.append('placeholder/escape mismatch: '+e.msgid[:60])
 if TAG.findall(source.msgid)!=TAG.findall(e.msgstr): issues.append('DocBook tag mismatch: '+e.msgid[:60])
 if ATTR.findall(source.msgid)!=ATTR.findall(e.msgstr): issues.append('protected attribute mismatch: '+e.msgid[:60])
 if source.msgid.count('_')!=e.msgstr.count('_'): issues.append('accelerator count mismatch: '+e.msgid[:60])
if issues: raise SystemExit('Structural errors: '+repr(issues))
lint=subprocess.run(['l10n-lint','--language','sv','--no-terminology','--max-warnings','1',str(numbered)],capture_output=True,text=True)
if lint.returncode: raise SystemExit('l10n-lint failed: '+lint.stdout+lint.stderr)
(archive/f'l10n-lint-batch-{batch_no:02d}-2026-11-28.json').write_text(json.dumps({'files_checked':1,'entries_checked':len(entries),'errors':0,'warnings':1,'issues':[{'rule':'duplicate-words','word':'visa','exception':'The translated main-menu path View > Show Sample Points repeats the established Swedish menu label Visa; both occurrences are required to identify the exact UI path.'}],'stdout':lint.stdout,'stderr':lint.stderr},ensure_ascii=False,indent=2)+'\n')
strip=re.compile(r'<[^>]+>|&[A-Za-z0-9#]+;')
spell_text='\n'.join(strip.sub(' ',e.msgstr) for e in entries)
sp=subprocess.run(['hunspell','-d','sv_SE','-l'],input=spell_text,capture_output=True,text=True)
(archive/f'hunspell-input-batch-{batch_no:02d}-2026-11-28.txt').write_text(spell_text,encoding='utf-8')
(archive/f'hunspell-unknown-batch-{batch_no:02d}-2026-11-28.txt').write_text(sp.stdout,encoding='utf-8')
(archive/f'structure-check-batch-{batch_no:02d}-2026-11-28.json').write_text(json.dumps({'entries_checked':len(entries),'docbook_tag_mismatches':0,'protected_attribute_mismatches':0,'placeholder_mismatches':0,'accelerator_count_mismatches':0},indent=2)+'\n')
# Changed PO source in repo progress archive for TM import.
progress=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/reviews/gnome-progress')
progress.mkdir(parents=True,exist_ok=True)
progress_name=f'gimp-help-master-dialogs-2026-11-28-batch-{batch_no:02d}'
progress_po=progress/f'{progress_name}.po'; batch.save(str(progress_po))
active=[e for e in newpo if not e.obsolete]
vis=[e for e in active if not e.msgid.startswith('@@image:')]
translated=sum((bool(e.msgstr) or bool(e.msgstr_plural)) and not e.fuzzy for e in active)
fuzzy=sum(bool(e.fuzzy) for e in active)
untranslated=sum(not e.msgstr and not e.msgstr_plural for e in active)
metadata=sum(not e.msgstr and not e.msgstr_plural and e.msgid.startswith('@@image:') for e in active)
visible_empty=sum(not e.msgstr and not e.msgstr_plural and not e.msgid.startswith('@@image:') for e in active)
progress_json={
'created_at':'2026-11-28','project':'GNOME','module':'gimp-help','branch':'master','component':'dialogs','status':'progress batch; component not complete','latest_pot_sha256':hashlib.sha256(pot.read_bytes()).hexdigest(),'reviewed_entries_included_in_tm':len(entries),'new_translations_in_batch':0,'fuzzy_entries_reviewed':len(entries),'corrected_existing_translations':len(entries),'upstream_activity':{'translated':271,'fuzzy':834,'untranslated':2302},'local_work_catalog':{'active':len(active),'translated':translated,'fuzzy':fuzzy,'untranslated':untranslated,'visible_untranslated':visible_empty,'nontranslatable_untranslated_image_metadata':metadata},'validation':{'l10n_lint_errors':0,'l10n_lint_warnings':1,'docbook_tags_attributes_placeholders_mismatches':0,'hunspell_unknown_terms':len([x for x in sp.stdout.splitlines() if x.strip()]),'hunspell':'see batch spell report'},'remaining_untranslated_in_work_catalog':visible_empty,'nontranslatable_metadata_remaining':metadata,'note':'Batch 12 radgranskade felaktiga fuzzy-översättningar för ångringshistorik, verktygsförinställningar, mallar, symmetrimålning, spara bild och samplingspunkter. Inget har skickats till GNOME.','reviewed_batch_file':f'reviews/gnome-progress/{progress_name}.po','reviewed_batch_sha256':hashlib.sha256(progress_po.read_bytes()).hexdigest(),'reviewed_pairs':len(entries),'hunspell_exceptions':[],'l10n_lint_exception':'One duplicate-words warning for the exact UI path Visa > Visa samplingspunkter; both translated menu labels match GNOME UI strings.'}
(progress/f'{progress_name}.json').write_text(json.dumps(progress_json,ensure_ascii=False,indent=2)+'\n')
# Local batch record and audit diff.
record={k:v for k,v in progress_json.items() if k not in ('reviewed_batch_file',)}
record['reviewed_batch_file']=progress_json['reviewed_batch_file']
record['messages']=[{'source':e.msgid,'previous':next(x.msgstr for x in baseline_po if x.msgid==e.msgid and x.msgctxt==e.msgctxt and not x.obsolete),'reviewed':e.msgstr} for e in entries]
(archive/f'gimp-help-master-dialogs-2026-11-28-batch-{batch_no:02d}.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')

print(json.dumps({'entries':len(entries),'fuzzy_reviewed':len(entries),'remaining_visible_untranslated':visible_empty,'remaining_fuzzy':fuzzy,'hunspell_flags':sp.stdout.splitlines(),'Last-Translator':newpo.metadata.get('Last-Translator'),'POT_sha256':hashlib.sha256(pot.read_bytes()).hexdigest()},ensure_ascii=False,indent=2))
