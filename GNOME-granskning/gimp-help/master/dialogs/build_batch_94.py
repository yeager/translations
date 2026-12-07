from copy import deepcopy
from pathlib import Path
from collections import Counter
from html import unescape
import hashlib,json,re,subprocess
import polib
root=Path(__file__).parent
catalog=root/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po'
upstream=root/'source/gimp-help.master.dialogs.2026-11-29-before-batch-94.sv.po'
pot_path=root/'source/gimp-help.master.dialogs.2026-11-29-before-batch-94.pot'
translations={
'ico':'ico',
'The <ulink url="https://en.wikipedia.org/wiki/ICO_(file_format)">Microsoft Windows Icon</ulink> format is used on Windows for displaying icons. It supports multiple icon sizes and color depths.':'Formatet <ulink url="https://en.wikipedia.org/wiki/ICO_(file_format)">Microsoft Windows Icon</ulink> används i Windows för att visa ikoner. Det stöder flera ikonstorlekar och färgdjup.',
'A related format is the <link linkend="file-cur-export">Microsoft Windows Cursor</link>. The export dialog shows all the icons available. For each icon size, there are several settings that can be changed.':'Ett närbesläktat format är <link linkend="file-cur-export">Microsoft Windows-muspekare</link>. Exportdialogrutan visar alla tillgängliga ikoner. För varje ikonstorlek finns flera inställningar att ändra.',
'For each icon size you can select in what format it should be saved. The available choices are:':'För varje ikonstorlek kan du välja i vilket format den ska sparas. Följande alternativ finns:',
'1 bpp, 1-bit alpha, 2-slot palette':'1 bpp, 1-bit alfa, palett med 2 platser',
'Indexed format with only two colors.':'Indexerat format med bara två färger.',
'4 bpp, 1-bit alpha, 16-slot palette':'4 bpp, 1-bit alfa, palett med 16 platser',
'Indexed format with only 16 colors.':'Indexerat format med bara 16 färger.',
'8 bpp, 1-bit alpha, 256-slot palette':'8 bpp, 1-bit alfa, palett med 256 platser',
'Indexed format with up to 256 colors.':'Indexerat format med upp till 256 färger.',
'24 bpp, 1-bit alpha, no palette':'24 bpp, 1-bit alfa, ingen palett',
'32 bpp, 8-bit alpha, no palette':'32 bpp, 8-bit alfa, ingen palett',
'The most common format is RGB with alpha channel.':'Det vanligaste formatet är RGB med alfakanal.',
'Compressed (PNG)':'Komprimerad (PNG)',
'When checked, the icons are saved as compressed PNG images. Note that not all programs support reading this type of icon.':'Om det här är markerat sparas ikonerna som komprimerade PNG-bilder. Tänk på att alla program inte kan läsa den här typen av ikon.',
'icns':'icns',
'The <ulink url="https://en.wikipedia.org/wiki/Apple_Icon_Image_format">Apple Icon</ulink> format is used on macOS for displaying icons. It supports icons of 16 × 12, 16 × 16, 18 × 18, 24 × 24, 32 × 32, 36 × 36, 48 × 48, 64 × 64, 128 × 128, 256 × 256, 512 × 512 and 1024 × 1024 pixels. The fixed-size icons can be scaled by the operating system and displayed at any intermediate size.':'Formatet <ulink url="https://en.wikipedia.org/wiki/Apple_Icon_Image_format">Apple-ikonbild</ulink> används i macOS för att visa ikoner. Det stöder ikoner i storlekarna 16 × 12, 16 × 16, 18 × 18, 24 × 24, 32 × 32, 36 × 36, 48 × 48, 64 × 64, 128 × 128, 256 × 256, 512 × 512 och 1024 × 1024 bildpunkter. Operativsystemet kan skala ikonerna från dessa fasta storlekar till valfri mellanliggande storlek.',
'The export dialog shows all the icons available. If there are invalid icon sizes, there will be a warning displayed. Layers with invalid sizes will not be exported. Layers will be shown from smallest to largest size, except that invalid sizes will be shown at the end.':'Exportdialogrutan visar alla tillgängliga ikoner. Om någon ikon har en ogiltig storlek visas en varning. Lager med ogiltiga storlekar exporteras inte. Lagren visas i storleksordning från minst till störst, med lager som har ogiltig storlek sist.',
'When checked, the color profile will be saved with the image.':'Om det här är markerat sparas färgprofilen tillsammans med bilden.',
'C':'C',
'HTML Table':'HTML-tabell',
'The html table export dialog allows you to export your image as an html file where the image is represented by a table of colored squares. A similar exporter is <link linkend="file-colorxhtml-export">Colored HTML text</link>.':'Med exportdialogrutan för HTML-tabeller kan du exportera bilden som en HTML-fil där den återges som en tabell med färgade rutor. En liknande exportfunktion är <link linkend="file-colorxhtml-export">Färgad HTML-text</link>.',
'You can export your image in this format when you choose the <quote>.htm</quote> extension, or explicitly choose <quote>HTML Table</quote> as file type in the export dialog.':'Du kan exportera bilden i det här formatet genom att välja filändelsen <quote>.htm</quote> eller uttryckligen välja <quote>HTML-tabell</quote> som filtyp i exportdialogrutan.',
'This generates very large html tables, even for smaller size images. This can slow down or even crash your browser.':'Det här skapar mycket stora HTML-tabeller, även för små bilder. Det kan göra webbläsaren långsam eller få den att krascha.',
'Generate full HTML document':'Skapa komplett HTML-dokument',
'When checked, a complete html document will be generated, instead of only the html for the table.':'Om det här är markerat skapas ett fullständigt HTML-dokument i stället för enbart HTML-koden för tabellen.',
'Table Creation Options':'Alternativ för att skapa tabeller',
'Use cellspan':'Använd cellutsträckning',
'If enabled, rectangular sections of identically colored blocks will be replaced by one large cell with <varname>ROWSPAN</varname> and <varname>COLSPAN</varname> html tags set to the correct size.':'Om det här är aktiverat slås rektangulära områden med block i samma färg ihop till en enda stor cell. Cellens HTML-taggar <varname>ROWSPAN</varname> och <varname>COLSPAN</varname> sätts till rätt värden.',
'Compress TD tags':'Komprimera TD-taggar',
'If enabled, no whitespace will be added between the html <varname>TD</varname> tags and the cell content. This is only necessary for pixel level positioning control.':'Om det här är aktiverat läggs inga blanksteg till mellan HTML-taggarna <varname>TD</varname> och cellinnehållet. Det behövs bara när positioneringen ska styras på bildpunktsnivå.',
}
full=polib.pofile(str(catalog));up=polib.pofile(str(upstream));pot=polib.pofile(str(pot_path));fm={e.msgid:e for e in full if e.msgid and not e.obsolete};um={e.msgid:e for e in up if e.msgid and not e.obsolete};pm={e.msgid:e for e in pot if e.msgid and not e.obsolete}
if len(translations)!=31:raise SystemExit(f'Expected 31 entries, got {len(translations)}')
batch=polib.POFile();batch.metadata=up.metadata.copy();orig=polib.POFile();orig.metadata=up.metadata.copy()
for src,target in translations.items():
 if src not in fm or src not in um or src not in pm:raise SystemExit('Missing current source '+src[:100])
 e=fm[src]
 if e.msgstr or e.fuzzy:raise SystemExit('Already filled '+src[:100])
 e.msgstr=target;batch.append(deepcopy(e));orig.append(um[src])
bpath=root/'gimp-help-master-dialogs-2026-11-29-batch-94.po';batch.save(str(bpath));orig.save(str(root/'gimp-help-master-dialogs-2026-11-29-batch-94-original.po'))
protected=re.compile(r'<[^>]+>|https?://[^\s<>]+|&(?:amp|lt|gt|quot|apos);|%(?:\d+\$)?[-+#0]*\d*(?:\.\d+)?[diouxXeEfFgGcrsa%]')
issues=[]
for e in batch:
 if Counter(protected.findall(pm[e.msgid].msgid))!=Counter(protected.findall(e.msgstr)):issues.append(e.msgid)
(root/'structure-check-batch-94-2026-11-29.json').write_text(json.dumps({'entries':len(batch),'mismatches':issues},ensure_ascii=False,indent=2)+'\n')
if issues:raise SystemExit(f'Protected format mismatch: {issues!r}')
import html
hi=root/'hunspell-input-batch-94-2026-11-29.txt';hi.write_text('\n'.join(html.unescape(re.sub(r'<[^>]+>',' ',e.msgstr)) for e in batch)+'\n')
h=subprocess.run(['hunspell','-d','sv_SE','-l',str(hi)],capture_output=True,text=True,check=True);unknown=sorted(set(h.stdout.splitlines()));(root/'hunspell-unknown-batch-94-2026-11-29.txt').write_text(h.stdout)
ref=polib.POFile();ref.metadata=pot.metadata.copy()
for e in batch:ref.append(pm[e.msgid])
rpath=root/'batch-94-reference.pot';ref.save(str(rpath))
l=subprocess.run(['l10n-lint','--language','sv','--reference',str(rpath),'--format','json',str(bpath)],capture_output=True,text=True)
(root/'l10n-lint-batch-94-2026-11-29.txt').write_text(l.stdout+(l.stderr or ''));lr=json.loads(l.stdout)
if l.returncode or lr.get('errors') or lr.get('warnings'):raise SystemExit(l.stdout)
active=[e for e in full if e.msgid and not e.obsolete];tr=sum(bool(e.msgstr) and not e.fuzzy for e in active);fu=sum(e.fuzzy for e in active);empty=sum(not e.msgstr for e in active)
full.save(str(catalog));full.save(str(root/'gimp-help.master.dialogs.sv.working-2026-11-29.po'))
(root/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po').write_text(str(full),encoding='utf8')
new=sum(e.msgid!=e.msgstr for e in batch)
meta={'created_at':'2026-11-29','project':'GNOME','module':'gimp-help','branch':'master','component':'dialogs','status':'progress batch; component not complete','latest_pot_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.pot','latest_pot_sha256':hashlib.sha256(pot_path.read_bytes()).hexdigest(),'reviewed_entries_included_in_tm':new,'new_translations_in_batch':new,'entries_filled_in_batch':len(batch),'corrected_existing_translations':0,'fuzzy_entries_reviewed':0,'upstream_activity':{'translated':271,'fuzzy':834,'untranslated':2302,'checked_at':'2026-11-29'},'local_work_catalog':{'active':len(active),'translated':tr,'fuzzy':fu,'empty':empty,'visible_untranslated':empty-62,'nontranslatable_image_metadata':62},'validation':{'format_mismatches':0,'l10n_lint_errors':lr.get('errors',0),'l10n_lint_warnings':lr.get('warnings',0),'hunspell_unknown_terms':unknown,'markup':'DocBook-taggar, URL:er och HTML-identifierare bevarade.','hunspell':'Dokumenteras efter manuell kontroll.'},'hunspell_exceptions':unknown,'remaining_untranslated_in_work_catalog':empty-62,'nontranslatable_metadata_remaining':62,'note':'Batch 94 granskade 31 poster om ICO/ICNS och HTML-tabeller; formatidentifierarna ico, icns och C behölls oförändrade. Ingen GNOME-inskickning.','reviewed_batch_file':'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-29-batch-94.po','reviewed_pairs':new,'reviewed_batch_sha256':hashlib.sha256(bpath.read_bytes()).hexdigest()}
(root/'gimp-help-master-dialogs-2026-11-29-batch-94.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(batch),'new':new,'translated':tr,'fuzzy':fu,'empty':empty,'visible_remaining':empty-62,'hunspell':unknown,'lint':lr},ensure_ascii=False))
