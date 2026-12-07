from pathlib import Path
import polib,json,hashlib,re,html,subprocess,difflib
from collections import Counter
root=Path(__file__).parent;work=root/'gimp-help.master.dialogs.sv.working-2026-11-28.po';pot_path=root/'latest-confirmed-2026-11-29.pot'
translations={
'Postscript':'PostScript',
'.ps':'.ps',
'.eps':'.eps',
'PS':'PS',
'EPS':'EPS',
'If you open a PostScript file in <acronym>GIMP</acronym>, a dialog opens where you can set how the file should be loaded. Note: the page selection settings only appear when there are at least two pages in the document.':'När du öppnar en PostScript-fil i <acronym>GIMP</acronym> visas en dialogruta där du kan ange hur filen ska läsas in. Obs! Sidvalsalternativen visas bara om dokumentet innehåller minst två sidor.',
'If this is checked, GIMP will use the bounding box information in the PostScript file to determine how much of the page to use: effectively, this is equivalent to cropping whitespace from the edges of the image. It is possible for a PostScript file to contain no bounding box information, in which case this option will be ignored.':'Om alternativet är markerat använder GIMP begränsningsramsinformationen i PostScript-filen för att avgöra hur mycket av sidan som ska användas: I praktiken motsvarar det att beskära bort tomt utrymme från bildens kanter. En PostScript-fil kan sakna begränsningsramsinformation, och då ignoreras alternativet.',
'Select <guilabel>B/W</guilabel> to have GIMP create the image as a 2-color indexed image, <guilabel>Gray</guilabel> for a grayscale image, or <guilabel>Color</guilabel> for an RGB image (see <xref linkend="gimp-concepts-image-types"/> for a full explanation of these different image modes). If you select <guilabel>Automatic</guilabel> then GIMP will try to determine the most suitable mode from the contents of the file.':'Välj <guilabel>S/V</guilabel> för att låta GIMP skapa bilden som en indexerad bild med två färger, <guilabel>Grå</guilabel> för en gråskalebild eller <guilabel>Färg</guilabel> för en RGB-bild. En fullständig förklaring av dessa bildlägen finns i <xref linkend="gimp-concepts-image-types"/>. Om du väljer <guilabel>Automatiskt</guilabel> försöker GIMP avgöra det lämpligaste läget utifrån filens innehåll.',
'You can choose to have GIMP apply <link linkend="glossary-antialiasing">anti-aliasing</link> separately for text and for graphics in the imported image. Choices are <guilabel>None</guilabel>, <guilabel>Weak</guilabel> and <guilabel>Strong</guilabel>. It determines how much anti-aliasing is applied: usually you should select <guilabel>Strong</guilabel>.':'Du kan låta GIMP använda <link linkend="glossary-antialiasing">kantutjämning</link> separat för text och grafik i den importerade bilden. Välj mellan <guilabel>Ingen</guilabel>, <guilabel>Svag</guilabel> och <guilabel>Stark</guilabel>. Alternativen anger graden av kantutjämning: vanligtvis bör du välja <guilabel>Stark</guilabel>.',
}
p=polib.pofile(str(work));pot=polib.pofile(str(pot_path));b=polib.POFile();b.metadata=p.metadata.copy();r=polib.POFile();r.metadata=pot.metadata.copy()
for m,t in translations.items():
 e=p.find(m);src=pot.find(m)
 if e is None or src is None:raise SystemExit('missing current source '+m[:90])
 if e.msgstr and 'fuzzy' not in e.flags:raise SystemExit('already translated '+m[:90])
 e.msgstr=t;e.flags=[f for f in e.flags if f!='fuzzy'];b.append(e);r.append(src)
p.save(str(work));bp=root/'gimp-help-master-dialogs-2026-11-29-batch-70.po';b.save(str(bp));rp=root/'batch-70-reference.pot';r.save(str(rp))
pat=re.compile(r'<[^>]+>|%\([^)]+\)[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|%[0-9]*\$?[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|&(?:amp|lt|gt|quot|apos);')
bad=[m for m,t in translations.items() if Counter(pat.findall(m))!=Counter(pat.findall(t))]
(root/'structure-check-batch-70-2026-11-29.json').write_text(json.dumps({'entries':len(b),'mismatches':bad},ensure_ascii=False,indent=2)+'\n')
if bad:raise SystemExit('protected tokens differ '+repr(bad))
hin=root/'hunspell-input-batch-70-2026-11-29.txt';hin.write_text('\n'.join(html.unescape(re.sub(r'<[^>]+>',' ',e.msgstr)).strip() for e in b)+'\n')
h=subprocess.run(['hunspell','-d','sv_SE','-l',str(hin)],capture_output=True,text=True);unknown=sorted(set(h.stdout.splitlines()));(root/'hunspell-unknown-batch-70-2026-11-29.txt').write_text(h.stdout)
l=subprocess.run(['l10n-lint','--language','sv','--reference',str(rp),'--format','json',str(bp)],capture_output=True,text=True);lr=json.loads(l.stdout);(root/'l10n-lint-batch-70-2026-11-29.json').write_text(json.dumps({'returncode':l.returncode,'stdout':l.stdout,'stderr':l.stderr},ensure_ascii=False,indent=2)+'\n')
if l.returncode or lr.get('errors') or lr.get('warnings'):raise SystemExit(l.stdout)
active=[e for e in p if e.msgid and not e.obsolete];tr=sum(bool(e.msgstr) and not e.fuzzy for e in active);fu=sum('fuzzy' in e.flags for e in active);empty=sum(not e.msgstr for e in active);sha=hashlib.sha256(pot_path.read_bytes()).hexdigest()
meta={'created_at':'2026-11-29','project':'GNOME','module':'gimp-help','branch':'master','component':'dialogs','status':'progress batch; component not complete','latest_pot_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.pot','latest_pot_sha256':sha,'reviewed_entries_included_in_tm':len(b),'new_translations_in_batch':len(b),'corrected_existing_translations':0,'fuzzy_entries_reviewed':0,'upstream_activity':{'translated':271,'fuzzy':834,'untranslated':2302,'checked_at':'2026-11-29'},'local_work_catalog':{'active':len(active),'translated':tr,'fuzzy':fu,'empty':empty,'visible_untranslated':empty-62,'nontranslatable_image_metadata':62},'validation':{'format_mismatches':0,'l10n_lint_errors':lr.get('errors',0),'l10n_lint_warnings':lr.get('warnings',0),'hunspell_unknown_terms':unknown,'markup':'DocBook-taggar, länkar och användargränssnittstexter bevarade; inga avvikelser.','hunspell':'Se dokumenterade undantag.'},'hunspell_exceptions':unknown,'remaining_untranslated_in_work_catalog':empty-62,'nontranslatable_metadata_remaining':62,'note':'Batch 70 fyllde nio strängar om PostScript-import. Ingen GNOME-inskickning.','reviewed_batch_file':'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-29-batch-70.po','reviewed_pairs':len(b),'reviewed_batch_sha256':hashlib.sha256(bp.read_bytes()).hexdigest()}
(root/'gimp-help-master-dialogs-2026-11-29-batch-70.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
(root/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-28.po').write_text(work.read_text());orig=(root/'upstream-current-2026-11-29.sv.po').read_text().splitlines(True);new=work.read_text().splitlines(True);(root/'progress.diff').write_text(''.join(difflib.unified_diff(orig,new,fromfile='GNOME aktuell 2026-11-29',tofile='sv granskad 2026-11-29')))
(root/'stats-current-2026-11-29.json').write_text(json.dumps({'active':len(active),'translated':tr,'fuzzy':fu,'untranslated':empty,'visible_untranslated':empty-62,'nontranslatable_image_metadata':62,'latest_pot_sha256':sha},ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(b),'translated',tr,'fuzzy',fu,'empty',empty,'visible_remaining',empty-62,'lint',lr,'hunspell',unknown)
