from copy import deepcopy
from pathlib import Path
from collections import Counter
from html import unescape
import hashlib,json,re,subprocess,html
import polib
root=Path(__file__).parent
catalog=root/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po';upstream=root/'source/gimp-help.master.dialogs.2026-11-29-before-batch-96.sv.po';pot_path=root/'source/gimp-help.master.dialogs.2026-11-29-before-batch-96.pot'
t={
'Frame disposal when unspecified':'Bildruteersättning när den inte anges',
'If this has not been set before, you can set how frames will be superimposed. You can select among three options:':'Om det här inte har angetts tidigare kan du välja hur bildrutorna ska läggas ovanpå varandra. Välj bland tre alternativ:',
"<guilabel>I don't care</guilabel>: you can use this option if all your layers are opaque. Layers will overwrite what is beneath.":'<guilabel>Spelar ingen roll</guilabel>: du kan använda alternativet om alla lager är opaka. Lager skriver över det som ligger under.',
'<guilabel>Cumulative layers (combine)</guilabel>: previous frames will not be deleted when a new one is displayed.':'<guilabel>Kumulativa lager (kombinera)</guilabel>: tidigare bildrutor tas inte bort när en ny visas.',
'<guilabel>One frame per layer (replace)</guilabel>: previous frames will be deleted before displaying a new frame.':'<guilabel>En bildruta per lager (ersätt)</guilabel>: tidigare bildrutor tas bort innan en ny visas.',
'Use delay entered above for all frames':'Använd fördröjningen ovan för alla bildrutor',
'The <guilabel>Delay between frames when unspecified</guilabel> value will be used for all frames.':'Värdet <guilabel>Fördröjning mellan bildrutor när den inte anges</guilabel> används för alla bildrutor.',
'Use disposal entered above for all frames':'Använd ersättningen ovan för alla bildrutor',
'The <guilabel>Frame disposal when unspecified</guilabel> value will be used for all frames.':'Värdet <guilabel>Bildruteersättning när den inte anges</guilabel> används för alla bildrutor.',
'This export dialog allows you to export your image as a <acronym>GIMP</acronym> brush. For details see <link linkend="file-gbr-export">Adding New Brushes</link>.':'Med den här exportdialogrutan kan du exportera bilden som en <acronym>GIMP</acronym>-pensel. Mer information finns i <link linkend="file-gbr-export">Lägga till nya penslar</link>.',
'fli':'fli',
'The FLI format was used by Autodesk Animator to store animation files. It was a widely used animation format in the 1990s.':'FLI-formatet användes av Autodesk Animator för att lagra animeringsfiler. Det var ett vanligt animeringsformat på 1990-talet.',
'The first frame (layer) to include.':'Den första bildrutan (lagret) som ska ingå.',
'To frame':'Till bildruta',
'The last frame (layer) to include, or -1 for all frames.':'Den sista bildrutan (lagret) som ska ingå, eller -1 för alla bildrutor.',
'Export Image as Flexible Image Transport System':'Exportera bild som Flexible Image Transport System',
'fits':'fits',
'You can export your image in fits format, which is short for <quote>Flexible Image Transport System</quote> format, when you choose the <quote>.fits</quote> extension, or explicitly choose <quote>Flexible Image Transport System</quote> as file type in the export dialog. This image format is commonly used for astronomical images.':'Du kan exportera bilden i FITS-format, en förkortning av formatet <quote>Flexible Image Transport System</quote>, genom att välja filändelsen <quote>.fits</quote> eller uttryckligen välja <quote>Flexible Image Transport System</quote> som filtyp i exportdialogrutan. Formatet används ofta för astronomiska bilder.',
'farbfeld':'farbfeld',
'.ff':'.ff',
'You can export your image in farbfeld format, when you choose the <quote>.ff</quote> extension, or explicitly choose <quote>Farbfeld</quote> as file type in the export dialog.':'Du kan exportera bilden i farbfeld-format genom att välja filändelsen <quote>.ff</quote> eller uttryckligen välja <quote>Farbfeld</quote> som filtyp i exportdialogrutan.',
'exr':'exr',
'The <ulink url="https://en.wikipedia.org/wiki/OpenEXR">OpenEXR</ulink> image format allows you to export as a <ulink url="https://en.wikipedia.org/wiki/High_dynamic_range">high dynamic range</ulink> multi-channel raster image. You can export your image in OpenEXR format, when you choose the <quote>.exr</quote> extension, or explicitly choose <quote>OpenEXR</quote> as file type in the export dialog.':'Bildformatet <ulink url="https://en.wikipedia.org/wiki/OpenEXR">OpenEXR</ulink> gör det möjligt att exportera rasterbilder med flera kanaler och <ulink url="https://en.wikipedia.org/wiki/High_dynamic_range">högt dynamiskt omfång</ulink>. Du kan exportera bilden i OpenEXR-format genom att välja filändelsen <quote>.exr</quote> eller uttryckligen välja <quote>OpenEXR</quote> som filtyp i exportdialogrutan.',
'eps':'eps',
'EPS, or <quote>Encapsulated PostScript</quote>, is, as the name suggests, a format that encapsulates a PostScript document, that is usable as a graphics file format. For more information see <ulink url="https://en.wikipedia.org/wiki/Encapsulated_PostScript">Encapsulated PostScript</ulink>.':'EPS, eller <quote>Encapsulated PostScript</quote>, är som namnet antyder ett format som kapslar in ett PostScript-dokument så att det kan användas som grafikfil. Mer information finns i <ulink url="https://en.wikipedia.org/wiki/Encapsulated_PostScript">Encapsulated PostScript</ulink>.',
'It is essentially a <ulink url="https://en.wikipedia.org/wiki/PostScript">PostScript</ulink> program saved as a single file that can include an image preview of the final output.':'Det är i grunden ett <ulink url="https://en.wikipedia.org/wiki/PostScript">PostScript</ulink>-program som sparas i en enda fil och kan innehålla en förhandsvisning av slutresultatet.',
'Export Image as Digital Imaging and Communications in Medicine image':'Exportera bild som DICOM-bild',
'DICOM':'DICOM',
'.dcm':'.dcm',
'You can export your image in DICOM format, which is short for <quote>Digital Imaging and Communications in Medicine</quote> format, when you choose the <quote>.dcm</quote> extension, or explicitly choose <quote>Digital Imaging and Communications in Medicine image</quote> as file type in the export dialog.':'Du kan exportera bilden i DICOM-format, en förkortning av <quote>Digital Imaging and Communications in Medicine</quote>, genom att välja filändelsen <quote>.dcm</quote> eller uttryckligen välja <quote>DICOM-bild</quote> som filtyp i exportdialogrutan. Formatet används ofta för medicinska bilder.',
'dds':'dds',
}
full=polib.pofile(str(catalog));u=polib.pofile(str(upstream));pot=polib.pofile(str(pot_path));fm={e.msgid:e for e in full if e.msgid and not e.obsolete};um={e.msgid:e for e in u if e.msgid and not e.obsolete};pm={e.msgid:e for e in pot if e.msgid and not e.obsolete}
if len(t)!=31:raise SystemExit(f'Expected 31, got {len(t)}')
b=polib.POFile();b.metadata=u.metadata.copy();o=polib.POFile();o.metadata=u.metadata.copy()
for src,target in t.items():
 if src not in fm or src not in um or src not in pm:raise SystemExit('Missing '+src[:90])
 e=fm[src]
 if e.msgstr or e.fuzzy:raise SystemExit('Already translated '+src[:90])
 e.msgstr=target;b.append(deepcopy(e));o.append(um[src])
bp=root/'gimp-help-master-dialogs-2026-11-29-batch-96.po';b.save(str(bp));o.save(str(root/'gimp-help-master-dialogs-2026-11-29-batch-96-original.po'))
protected=re.compile(r'<[^>]+>|https?://[^\s<>]+|&(?:amp|lt|gt|quot|apos);|%(?:\d+\$)?[-+#0]*\d*(?:\.\d+)?[diouxXeEfFgGcrsa%]');bad=[e.msgid for e in b if Counter(protected.findall(pm[e.msgid].msgid))!=Counter(protected.findall(e.msgstr))];(root/'structure-check-batch-96-2026-11-29.json').write_text(json.dumps({'entries':len(b),'mismatches':bad},ensure_ascii=False,indent=2)+'\n')
if bad:raise SystemExit('format mismatches '+repr(bad))
hi=root/'hunspell-input-batch-96-2026-11-29.txt';hi.write_text('\n'.join(html.unescape(re.sub(r'<[^>]+>',' ',e.msgstr)) for e in b)+'\n');h=subprocess.run(['hunspell','-d','sv_SE','-l',str(hi)],capture_output=True,text=True,check=True);unknown=sorted(set(h.stdout.splitlines()));(root/'hunspell-unknown-batch-96-2026-11-29.txt').write_text(h.stdout)
ref=polib.POFile();ref.metadata=pot.metadata.copy()
for e in b:ref.append(pm[e.msgid])
rp=root/'batch-96-reference.pot';ref.save(str(rp));l=subprocess.run(['l10n-lint','--language','sv','--reference',str(rp),'--format','json',str(bp)],capture_output=True,text=True);(root/'l10n-lint-batch-96-2026-11-29.txt').write_text(l.stdout+(l.stderr or ''));lr=json.loads(l.stdout)
if l.returncode or lr.get('errors') or lr.get('warnings'):raise SystemExit(l.stdout)
active=[e for e in full if e.msgid and not e.obsolete];tr=sum(bool(e.msgstr) and not e.fuzzy for e in active);fu=sum(e.fuzzy for e in active);empty=sum(not e.msgstr for e in active)
full.save(str(catalog));full.save(str(root/'gimp-help.master.dialogs.sv.working-2026-11-29.po'));(root/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po').write_text(str(full),encoding='utf8');new=sum(e.msgid!=e.msgstr for e in b)
meta={'created_at':'2026-11-29','project':'GNOME','module':'gimp-help','branch':'master','component':'dialogs','status':'progress batch; component not complete','latest_pot_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.pot','latest_pot_sha256':hashlib.sha256(pot_path.read_bytes()).hexdigest(),'reviewed_entries_included_in_tm':new,'new_translations_in_batch':new,'entries_filled_in_batch':len(b),'corrected_existing_translations':0,'fuzzy_entries_reviewed':0,'upstream_activity':{'translated':271,'fuzzy':834,'untranslated':2302,'checked_at':'2026-11-29'},'local_work_catalog':{'active':len(active),'translated':tr,'fuzzy':fu,'empty':empty,'visible_untranslated':empty-62,'nontranslatable_image_metadata':62},'validation':{'format_mismatches':0,'l10n_lint_errors':lr.get('errors',0),'l10n_lint_warnings':lr.get('warnings',0),'hunspell_unknown_terms':unknown,'markup':'DocBook, links, URLs and technical identifiers preserved.','hunspell':'Exceptions need manual documentation.'},'hunspell_exceptions':unknown,'remaining_untranslated_in_work_catalog':empty-62,'nontranslatable_metadata_remaining':62,'note':'Batch 96 granskade 31 poster om GIF-bildrutehantering, penslar, FLI, FITS, farbfeld, OpenEXR, EPS och DICOM; filformat- och medicinska standardnamn bevarades. Ingen GNOME-inskickning.','reviewed_batch_file':'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-29-batch-96.po','reviewed_pairs':new,'reviewed_batch_sha256':hashlib.sha256(bp.read_bytes()).hexdigest()}
(root/'gimp-help-master-dialogs-2026-11-29-batch-96.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'reviewed':len(b),'new':new,'translated':tr,'fuzzy':fu,'empty':empty,'visible_remaining':empty-62,'hunspell':unknown,'lint':lr},ensure_ascii=False))
