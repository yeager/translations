from pathlib import Path
import polib, json, hashlib, re, html, subprocess, difflib
from collections import Counter
root=Path(__file__).parent
work=root/'gimp-help.master.dialogs.sv.working-2026-11-28.po'
pot_path=root/'latest-confirmed-2026-11-29.pot'
translations={
'Most of the commands in this menu have already been documented above, or elsewhere:':'De flesta kommandona i den här menyn har redan dokumenterats ovan eller på andra ställen:',
'Edit Text on Canvas':'Redigera text på ritytan',
'Edit Vector on Canvas':'Redigera vektor på ritytan',
'This command only shows up for <link linkend="gimp-layer-type-text-layer">Text</link> and <link linkend="gimp-layer-type-vector-layer">Vector</link> layers. Using this command will active the text and path tool respectively, and allows you to edit the text or vector properties of the layer.':'Det här kommandot visas bara för lager av typen <link linkend="gimp-layer-type-text-layer">Text</link> och <link linkend="gimp-layer-type-vector-layer">Vektor</link>. Kommandot aktiverar textverktyget respektive banverktyget, så att du kan redigera lagrets text- eller vektoregenskaper.',
'Except for <guilabel>Width</guilabel>, <guilabel>Height</guilabel>, and <guilabel>Fill with</guilabel>, this dialog is the same as the <link linkend="gimp-new-layer-dialog">New Layer Dialog</link>. For information about the layer attributes we therefore refer to the documentation for that dialog.':'Förutom <guilabel>Bredd</guilabel>, <guilabel>Höjd</guilabel> och <guilabel>Fyll med</guilabel> är den här dialogrutan likadan som <link linkend="gimp-new-layer-dialog">dialogrutan Nytt lager</link>. Information om lageregenskaperna finns därför i dokumentationen för den dialogrutan.',
'Depending on the type of layer, there may be some extra properties shown at the bottom of the dialog, followed by a list of Layer Effects connected to this layer.':'Beroende på lagertyp kan ytterligare egenskaper visas längst ned i dialogrutan, följt av en lista över lagereffekter som hör till lagret.',
'Associated path':'Associerad bana',
'This shows the name of the path that is used for the current layer. If your image has more than one path, you can select a different path to be used for this vector layer.':'Här visas namnet på banan som används för det aktuella lagret. Om bilden innehåller flera banor kan du välja en annan bana för vektorlagret.',
'This shows the name of the linked image for this link layer. You can change the linked image by clicking the name. A regular file open dialog will appear where you can select an image to be used for the link layer.':'Här visas namnet på den länkade bilden för det här länklagret. Klicka på namnet om du vill byta bild. Då öppnas en vanlig filöppningsdialog där du kan välja en bild för länklagret.',
'Store with absolute path':'Lagra med absolut sökväg',
'By default, the location of the linked image is stored with a path relative to the current .XCF image. This allows you to easily move the main image together with any linked images to a new location.':'Som standard lagras den länkade bildens plats med en sökväg som är relativ till den aktuella .XCF-bilden. Då kan du enkelt flytta huvudbilden tillsammans med eventuella länkade bilder till en ny plats.',
'When this option is checked, the location of the linked image will be stored with its absolute path. Unless your linked image is in a completely separate location, there usually is no reason to change this setting.':'När det här alternativet är markerat lagras den länkade bildens plats med dess absoluta sökväg. Det finns vanligtvis ingen anledning att ändra inställningen, såvida den länkade bilden inte finns på en helt separat plats.',
'This shows the list of Layer Effects that are attached to the current layer. The only property of the layer effects you can change here is the visibility.':'Här visas listan över lagereffekter som är kopplade till det aktuella lagret. Den enda egenskap hos lagereffekterna som du kan ändra här är synligheten.',
'Blend Space submenu':'Undermenyn Toningsrymd',
'Composite Space submenu':'Undermenyn Kompositrymd',
'Composite Mode submenu':'Undermenyn Kompositläge',
'See <link linkend="gimp-layer-composite-mode">Composite mode</link> in the New Layer dialog.':'Se <link linkend="gimp-layer-composite-mode">Kompositläge</link> i dialogrutan Nytt lager.',
'See the <link linkend="gimp-layer-color-tag">Color tag</link> documentation in the New Layer dialog.':'Se dokumentationen om <link linkend="gimp-layer-color-tag">Färgetikett</link> i dialogrutan Nytt lager.',
'Merge Down':'Sammanfoga nedåt',
'These commands are explained above, see layer characteristics.':'De här kommandona förklaras ovan under lageregenskaper.',
'New from Visible':'Ny från synligt',
'See the <link linkend="gimp-layer-new-from-visible">New from Visible</link> menu command documentation.':'Se dokumentationen om menykommandot <link linkend="gimp-layer-new-from-visible">Ny från synligt</link>.',
'Rasterize':'Rastrera',
}
p=polib.pofile(str(work));pot=polib.pofile(str(pot_path));batch=polib.POFile();batch.metadata=p.metadata.copy();ref=polib.POFile();ref.metadata=pot.metadata.copy()
for m,t in translations.items():
 e=p.find(m);src=pot.find(m)
 if e is None or src is None: raise SystemExit('not current: '+m[:90])
 if e.msgstr and 'fuzzy' not in e.flags: raise SystemExit('already translated: '+m[:90])
 e.msgstr=t;e.flags=[f for f in e.flags if f!='fuzzy'];batch.append(e);ref.append(src)
p.save(str(work));batchpath=root/'gimp-help-master-dialogs-2026-11-29-batch-62.po';batch.save(str(batchpath));refpath=root/'batch-62-reference.pot';ref.save(str(refpath))
pat=re.compile(r'<[^>]+>|%\([^)]+\)[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|%[0-9]*\$?[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|&(?:amp|lt|gt|quot|apos);')
bad=[m for m,t in translations.items() if Counter(pat.findall(m))!=Counter(pat.findall(t))]
(root/'structure-check-batch-62-2026-11-29.json').write_text(json.dumps({'entries':len(batch),'mismatches':bad},ensure_ascii=False,indent=2)+'\n')
if bad: raise SystemExit('protected token mismatch: '+repr(bad))
plain=[html.unescape(re.sub(r'<[^>]+>',' ',e.msgstr)) for e in batch]
hin=root/'hunspell-input-batch-62-2026-11-29.txt';hin.write_text('\n'.join(plain)+'\n')
h=subprocess.run(['hunspell','-d','sv_SE','-l',str(hin)],capture_output=True,text=True)
(root/'hunspell-unknown-batch-62-2026-11-29.txt').write_text(h.stdout)
l=subprocess.run(['l10n-lint','--language','sv','--reference',str(refpath),'--format','json',str(batchpath)],capture_output=True,text=True)
try: lr=json.loads(l.stdout)
except: raise SystemExit(f'l10n-lint output invalid: {l.stdout}\n{l.stderr}')
(root/'l10n-lint-batch-62-2026-11-29.json').write_text(json.dumps({'returncode':l.returncode,'stdout':l.stdout,'stderr':l.stderr},ensure_ascii=False,indent=2)+'\n')
if l.returncode or lr.get('errors',0) or lr.get('warnings',0): raise SystemExit('l10n-lint needs review: '+l.stdout)
active=[e for e in p if e.msgid and not e.obsolete];tr=sum(bool(e.msgstr) and not e.fuzzy for e in active);fu=sum(e.fuzzy for e in active);emp=sum(not e.msgstr for e in active)
sha=hashlib.sha256(pot_path.read_bytes()).hexdigest()
meta={'created_at':'2026-11-29','project':'GNOME','module':'gimp-help','branch':'master','component':'dialogs','status':'progress batch; component not complete','latest_pot_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.pot','latest_pot_sha256':sha,'reviewed_entries_included_in_tm':len(batch),'new_translations_in_batch':len(translations),'corrected_existing_translations':0,'fuzzy_entries_reviewed':0,'upstream_activity':{'translated':271,'fuzzy':834,'untranslated':2302,'checked_at':'2026-11-29'},'local_work_catalog':{'active':len(active),'translated':tr,'fuzzy':fu,'empty':emp,'visible_untranslated':emp-62,'nontranslatable_image_metadata':62},'validation':{'format_mismatches':0,'l10n_lint_errors':lr.get('errors',0),'l10n_lint_warnings':lr.get('warnings',0),'hunspell_unknown_terms':sorted(set(h.stdout.splitlines())),'markup':'DocBook-taggar och länkar jämförda; inga avvikelser.','hunspell':'Se undantag nedan vid behov.'},'hunspell_exceptions':sorted(set(h.stdout.splitlines())),'remaining_untranslated_in_work_catalog':emp-62,'nontranslatable_metadata_remaining':62,'note':'Batch 62 översatte 22 strängar om lagerdialogens menyer, länkade bilder och lageregenskaper. Ingen GNOME-inskickning.','reviewed_batch_file':'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-29-batch-62.po','reviewed_pairs':len(batch),'reviewed_batch_sha256':hashlib.sha256(batchpath.read_bytes()).hexdigest()}
(root/'gimp-help-master-dialogs-2026-11-29-batch-62.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
(root/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-28.po').write_text(work.read_text())
orig=(root/'upstream-current-2026-11-29.sv.po').read_text().splitlines(True);new=work.read_text().splitlines(True)
(root/'progress.diff').write_text(''.join(difflib.unified_diff(orig,new,fromfile='GNOME aktuell 2026-11-29',tofile='sv granskad 2026-11-29')))
(root/'stats-current-2026-11-29.json').write_text(json.dumps({'active':len(active),'translated':tr,'fuzzy':fu,'untranslated':emp,'visible_untranslated':emp-62,'nontranslatable_image_metadata':62,'latest_pot_sha256':sha},ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(batch),'translated',tr,'fuzzy',fu,'empty',emp,'visible_remaining',emp-62,'lint',l.returncode,lr,'hunspell',repr(h.stdout))
