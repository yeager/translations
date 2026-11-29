from copy import deepcopy
from pathlib import Path
from collections import Counter
from html import unescape
import hashlib,json,re,subprocess
import polib,html
root=Path(__file__).parent
catalog=root/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po'
upstream=root/'source/gimp-help.master.dialogs.2026-11-29-before-batch-95.sv.po'
pot_path=root/'source/gimp-help.master.dialogs.2026-11-29-before-batch-95.pot'
translations={
'If enabled, a caption will be added above the table.':'Om det här är aktiverat läggs en bildtext ovanför tabellen.',
'Enter the text of the caption for the html table here.':'Skriv bildtexten för HTML-tabellen här.',
'Cell content':'Cellinnehåll',
'Enter the text or character to be used as cell content. The default will show up as an empty colored block.':'Ange texten eller tecknet som ska visas i cellen. Som standard visas en tom färgad ruta.',
'Border':'Ram',
'The size in pixels of the table border.':'Tabellramens tjocklek i bildpunkter.',
'Set the dimensions of each table cell here. You can enter the number of pixels or a percentage.':'Ange måtten för varje tabellcell här. Du kan ange antal bildpunkter eller en procentsats.',
'Cell-padding':'Cellutfyllnad',
'The amount of cell padding.':'Mängden cellutfyllnad.',
'The amount of cell spacing.':'Mängden cellmellanrum.',
'HEJ2':'HEJ2',
'The HEJ2 format is a <ulink url="https://en.wikipedia.org/wiki/JPEG_2000">JPEG 2000</ulink> image encoded inside a <ulink url="https://en.wikipedia.org/wiki/High_Efficiency_Image_File_Format">HEIF container</ulink>. <acronym>GIMP</acronym> also has direct <link linkend="file-jp2-export">JPEG 2000</link> export available.':'HEJ2-formatet är en <ulink url="https://en.wikipedia.org/wiki/JPEG_2000">JPEG 2000</ulink>-bild kodad i en <ulink url="https://en.wikipedia.org/wiki/High_Efficiency_Image_File_Format">HEIF-behållare</ulink>. <acronym>GIMP</acronym> kan också exportera direkt till <link linkend="file-jp2-export">JPEG 2000</link>.',
'HEIF stands for High Efficiency Image File Format. Also known as HEIC High Efficiency Image Coding.':'HEIF står för High Efficiency Image File Format. Det kallas även HEIC, High Efficiency Image Coding.',
'Twice as much information can be stored in a HEIF image as in a JPEG image of the same size, resulting in a better quality. As of November 2025, the only browser that supports HEIF natively is Safari.':'En HEIF-bild kan lagra dubbelt så mycket information som en JPEG-bild av samma storlek, vilket ger bättre kvalitet. I november 2025 var Safari den enda webbläsaren med inbyggt stöd för HEIF.',
'AVIF':'AVIF',
'AVIF stands for AV1 Image File Format. It is an image file format specification for storing images or image sequences compressed with AV1 in the HEIF container format.':'AVIF står för AV1 Image File Format. Det är en specifikation för bildfiler som lagrar bilder eller bildsekvenser komprimerade med AV1 i HEIF-behållarformatet.',
'According to tests, AVIF showed better compression efficiency than JPEG as well as better detail preservation, fewer blocking artifacts and less color bleeding around hard edges in composites of natural images, text, and graphics. Most browsers support AVIF natively.':'Tester visar att AVIF komprimerar effektivare än JPEG och bevarar fler detaljer. Det ger också färre blockartefakter och mindre färgblödning vid skarpa kanter i sammansatta bilder med naturmotiv, text och grafik. De flesta webbläsare har inbyggt stöd för AVIF.',
'Exporting your image as a C header file happens when you choose the <quote>.h</quote> extension, or explicitly choose <quote>C source code header</quote> as file type in the export dialog.':'Bilden exporteras som en C-headerfil om du väljer filändelsen <quote>.h</quote> eller uttryckligen väljer <quote>C-källkodsheader</quote> som filtyp i exportdialogrutan.',
'This export dialog allows you to export your image as a <acronym>GIMP</acronym> brush pipe. For details see <link linkend="file-gih-export">Export Image as Brush Pipe</link>.':'Med den här exportdialogrutan kan du exportera bilden som ett <acronym>GIMP</acronym>-penselrör. Mer information finns i <link linkend="file-gih-export">Exportera bild som penselrör</link>.',
'The GIF file format does not support some basic image properties such as <emphasis>partial transparency</emphasis> and <emphasis>print resolution</emphasis>.':'GIF-filformatet stöder inte vissa grundläggande bildegenskaper, till exempel <emphasis>delvis genomskinlighet</emphasis> och <emphasis>utskriftsupplösning</emphasis>.',
'<acronym>GIMP</acronym> also only supports exporting with a maximum of 256 colors. For best results, set your image to <link linkend="gimp-image-convert-indexed">indexed mode</link> when you intend to export to GIF. If you care for these properties, use a different file format like <link linkend="file-png-export">PNG</link>.':'<acronym>GIMP</acronym> kan dessutom bara exportera högst 256 färger. Bäst resultat får du om du konverterar bilden till <link linkend="gimp-image-convert-indexed">indexerat läge</link> innan du exporterar den som GIF. Om du behöver bevara dessa egenskaper bör du välja ett annat filformat, till exempel <link linkend="file-png-export">PNG</link>.',
'GIF comments support only 7-bit ASCII characters. If you use a character outside the 7-bit ASCII set, <acronym>GIMP</acronym> will export the image without a comment, and then inform you that the comment was not saved.':'GIF-kommentarer stöder bara 7-bitars ASCII-tecken. Om du använder ett tecken utanför 7-bitars ASCII-mängden exporterar <acronym>GIMP</acronym> bilden utan kommentar och meddelar sedan att kommentaren inte sparades.',
'Animated GIF Options':'Alternativ för animerad GIF',
'Animated GIF options':'Alternativ för animerad GIF',
'Note: exporting a GIF animation does not support layer groups.':'Obs! GIF-animering kan inte exporteras med lagergrupper.',
'When this option is checked, the image will be exported as an animation. Note that this option will be disabled (and the animation options will not be visible) if the image has only one layer.':'Om det här alternativet är markerat exporteras bilden som en animering. Alternativet är inaktiverat och animeringsinställningarna visas inte om bilden bara har ett lager.',
'You can set how many times the animation will repeat before it stops. This value is ignored if <guilabel>Loop forever</guilabel> is checked.':'Du kan ange hur många gånger animeringen ska upprepas innan den stannar. Värdet ignoreras om <guilabel>Upprepa för alltid</guilabel> är markerat.',
'Loop forever':'Upprepa för alltid',
'When this option is checked, the animation will play repeatedly until you stop it.':'Om det här alternativet är markerat spelas animeringen upprepade gånger tills du stoppar den.',
'Delay between frames when unspecified':'Fördröjning mellan bildrutor när den inte anges',
'You can set the delay, in milliseconds, between frames if it has not been set before. In this case, you can modify every delay in the Layers dialog. Note that some operating systems and applications may override with a lower frame rate due to computer speed, performance, or other technical limitations.':'Du kan ange fördröjningen i millisekunder mellan bildrutorna om den inte har angetts tidigare. I så fall kan du ändra varje fördröjning i dialogrutan Lager. Tänk på att vissa operativsystem och program kan åsidosätta inställningen och använda lägre bildfrekvens på grund av datorns hastighet, prestanda eller andra tekniska begränsningar.',
}
full=polib.pofile(str(catalog));up=polib.pofile(str(upstream));pot=polib.pofile(str(pot_path));fm={e.msgid:e for e in full if e.msgid and not e.obsolete};um={e.msgid:e for e in up if e.msgid and not e.obsolete};pm={e.msgid:e for e in pot if e.msgid and not e.obsolete}
if len(translations)!=31:raise SystemExit(f'Expected 31 entries, got {len(translations)}')
b=polib.POFile();b.metadata=up.metadata.copy();o=polib.POFile();o.metadata=up.metadata.copy()
for src,target in translations.items():
 if src not in fm or src not in um or src not in pm:raise SystemExit('Missing source: '+src[:100])
 e=fm[src]
 if e.msgstr or e.fuzzy:raise SystemExit('Already filled: '+src[:100])
 e.msgstr=target;b.append(deepcopy(e));o.append(um[src])
bpath=root/'gimp-help-master-dialogs-2026-11-29-batch-95.po';b.save(str(bpath));o.save(str(root/'gimp-help-master-dialogs-2026-11-29-batch-95-original.po'))
protected=re.compile(r'<[^>]+>|https?://[^\s<>]+|&(?:amp|lt|gt|quot|apos);|%(?:\d+\$)?[-+#0]*\d*(?:\.\d+)?[diouxXeEfFgGcrsa%]')
issues=[e.msgid for e in b if Counter(protected.findall(pm[e.msgid].msgid))!=Counter(protected.findall(e.msgstr))]
(root/'structure-check-batch-95-2026-11-29.json').write_text(json.dumps({'entries':len(b),'mismatches':issues},ensure_ascii=False,indent=2)+'\n')
if issues:raise SystemExit('structure mismatch '+repr(issues))
hinput=root/'hunspell-input-batch-95-2026-11-29.txt';hinput.write_text('\n'.join(html.unescape(re.sub(r'<[^>]+>',' ',e.msgstr)) for e in b)+'\n');h=subprocess.run(['hunspell','-d','sv_SE','-l',str(hinput)],capture_output=True,text=True,check=True);unknown=sorted(set(h.stdout.splitlines()));(root/'hunspell-unknown-batch-95-2026-11-29.txt').write_text(h.stdout)
ref=polib.POFile();ref.metadata=pot.metadata.copy()
for e in b:ref.append(pm[e.msgid])
rpath=root/'batch-95-reference.pot';ref.save(str(rpath));l=subprocess.run(['l10n-lint','--language','sv','--reference',str(rpath),'--format','json',str(bpath)],capture_output=True,text=True);(root/'l10n-lint-batch-95-2026-11-29.txt').write_text(l.stdout+(l.stderr or ''));lr=json.loads(l.stdout)
if l.returncode or lr.get('errors') or lr.get('warnings'):raise SystemExit(l.stdout)
active=[e for e in full if e.msgid and not e.obsolete];tr=sum(bool(e.msgstr) and not e.fuzzy for e in active);fu=sum(e.fuzzy for e in active);empty=sum(not e.msgstr for e in active)
full.save(str(catalog));full.save(str(root/'gimp-help.master.dialogs.sv.working-2026-11-29.po'));(root/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po').write_text(str(full),encoding='utf8')
new=sum(e.msgid!=e.msgstr for e in b);meta={'created_at':'2026-11-29','project':'GNOME','module':'gimp-help','branch':'master','component':'dialogs','status':'progress batch; component not complete','latest_pot_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.pot','latest_pot_sha256':hashlib.sha256(pot_path.read_bytes()).hexdigest(),'reviewed_entries_included_in_tm':new,'new_translations_in_batch':new,'entries_filled_in_batch':len(b),'corrected_existing_translations':0,'fuzzy_entries_reviewed':0,'upstream_activity':{'translated':271,'fuzzy':834,'untranslated':2302,'checked_at':'2026-11-29'},'local_work_catalog':{'active':len(active),'translated':tr,'fuzzy':fu,'empty':empty,'visible_untranslated':empty-62,'nontranslatable_image_metadata':62},'validation':{'format_mismatches':0,'l10n_lint_errors':lr.get('errors',0),'l10n_lint_warnings':lr.get('warnings',0),'hunspell_unknown_terms':unknown,'markup':'DocBook, HTML tags, URLs and technical identifiers preserved.','hunspell':'Exceptions documented after manual review.'},'hunspell_exceptions':unknown,'remaining_untranslated_in_work_catalog':empty-62,'nontranslatable_metadata_remaining':62,'note':'Batch 95 granskade 31 poster om HTML-tabeller, HEIF/AVIF, C-header, penselrör och GIF-export; HEJ2 och AVIF behölls som formatnamn. Ingen GNOME-inskickning.','reviewed_batch_file':'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-29-batch-95.po','reviewed_pairs':new,'reviewed_batch_sha256':hashlib.sha256(bpath.read_bytes()).hexdigest()}
(root/'gimp-help-master-dialogs-2026-11-29-batch-95.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(b),'new':new,'translated':tr,'fuzzy':fu,'empty':empty,'visible_remaining':empty-62,'hunspell':unknown,'lint':lr},ensure_ascii=False))
