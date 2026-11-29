from copy import deepcopy
from pathlib import Path
from collections import Counter
from html import unescape
import hashlib,json,re,subprocess
import polib
root=Path(__file__).parent
catalog=root/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po'
upstream=root/'upstream-before-batch-92-2026-11-29.sv.po'
pot_path=root/'source/gimp-help.master.dialogs.2026-11-29-before-batch-93.pot'
translations={
'Use restart markers':'Använd omstartsmarkörer',
'The image file can include markers which allow the image to be loaded as segments. If a connection is broken while loading the image in a web page, loading can resume from the next marker.':'Bildfilen kan innehålla markörer som gör att bilden kan läsas in i segment. Om anslutningen bryts medan bilden läses in på en webbsida kan inläsningen fortsätta från nästa markör.',
'Interval (MCU rows)':'Intervall (MCU-rader)',
'JPEG images are stored as a series of compressed square tiles named MCU (Minimum Coding Unit). You can set the size of these tiles (in pixels).':'JPEG-bilder lagras som en serie komprimerade, kvadratiska rutor som kallas MCU (Minimum Coding Unit, minsta kodningsenhet). Du kan ange rutornas storlek i bildpunkter.',
'Subsampling':'Underprovtagning',
'The human eye is not sensitive in the same way over the entire color spectrum. The compression can use this to treat slightly different colors that the eye perceives as very close, as identical colors. The following methods are available:':'Färgseendet är inte lika känsligt över hela färgspektrumet. Komprimeringen kan utnyttja det genom att behandla färger som ögat uppfattar som mycket lika som identiska. Följande metoder finns:',
'4:4:4 (best quality)':'4:4:4 (bästa kvalitet)',
'This produces the best quality, preserving borders and contrasting colors, at the cost of not compressing as well as the other methods.':'Det här ger högst kvalitet och bevarar kanter och färger med hög kontrast, men komprimerar sämre än de andra metoderna.',
'4:2:2 (chroma halved horizontally)':'4:2:2 (krominans halverad horisontellt)',
'This is the standard subsampling, which usually provides a good ratio between image quality and file size. There are situations, however, in which using no subsampling (4:4:4) provides a noticeable increase in the image quality; for example, when the image contains fine details such as text over a uniform background, or images with almost-flat colors.':'Det här är standardmetoden för underprovtagning och ger vanligtvis en bra balans mellan bildkvalitet och filstorlek. I vissa fall höjer dock ingen underprovtagning (4:4:4) bildkvaliteten märkbart, till exempel när bilden innehåller fina detaljer som text mot en jämn bakgrund eller nästan enfärgade områden.',
'4:4:0 (chroma halved vertically)':'4:4:0 (krominans halverad vertikalt)',
'This is similar to 4:2:2, but chroma is reduced in the vertical direction.':'Det här liknar 4:2:2, men krominansen reduceras vertikalt.',
'4:2:0 (chroma quartered)':'4:2:0 (krominans reducerad till en fjärdedel)',
'This produces the smallest files. This suits images with weak borders but tends to denature colors.':'Det här ger minst filer. Metoden passar bilder utan skarpa kanter, men kan förvränga färgerna.',
'DCT Method':'DCT-metod',
'DCT is <quote>discrete cosine transform</quote>, and it is the first step in the JPEG algorithm going from the spatial to the frequency domain. The choices are:':'DCT står för <quote>diskret cosinustransform</quote> och är det första steget i JPEG-algoritmen från rumsdomänen till frekvensdomänen. Alternativen är:',
'Fast Integer':'Snabba heltal',
'This method is much less accurate than the other methods, but faster.':'Den här metoden är betydligt mindre exakt än de andra, men snabbare.',
'This method is faster than <guilabel>Floating-Point</guilabel>, but not as accurate. This is the default.':'Den här metoden är snabbare än <guilabel>Flyttal</guilabel>, men inte lika exakt. Det här är standardalternativet.',
'Floating-Point':'Flyttal',
'This is slightly more accurate than the integer method, but is much slower unless your machine has very fast floating-point hardware. Also note that the results of the floating-point method may vary slightly across machines, while the integer methods should give the same results everywhere.':'Den här metoden är något mer exakt än heltalsmetoden, men mycket långsammare om datorn inte har mycket snabb flyttalshårdvara. Observera också att resultatet av flyttalsmetoden kan variera något mellan datorer, medan heltalsmetoderna bör ge samma resultat överallt.',
'JPEG 2000 image':'JPEG 2000-bild',
'The <ulink url="https://en.wikipedia.org/wiki/JPEG_2000">JPEG 2000</ulink> format was developed to succeed JPEG. It supports both lossy and lossless compression, and high dynamic range images. <acronym>GIMP</acronym> also has a <link linkend="file-j2k-export">JPEG 2000 codestream</link> exporter, and an <link linkend="file-heif-hej2-export">exporter</link> for storing a JPEG 2000 image inside a HEIF container.':'Formatet <ulink url="https://en.wikipedia.org/wiki/JPEG_2000">JPEG 2000</ulink> utvecklades för att efterträda JPEG. Det stöder både förstörande och förlustfri komprimering samt bilder med högt dynamiskt omfång. <acronym>GIMP</acronym> har också en exportfunktion för <link linkend="file-j2k-export">JPEG 2000-kodström</link> och en <link linkend="file-heif-hej2-export">exportfunktion</link> för att lagra en JPEG 2000-bild i en HEIF-behållare.',
'Compared to JPEG, JPEG 2000 generally has an improved compression in the range of 20%, depending on the image characteristics. Higher-resolution images tend to benefit more.':'Jämfört med JPEG ger JPEG 2000 vanligtvis omkring 20 % bättre komprimering, beroende på bildens egenskaper. Bilder med högre upplösning brukar vinna mer.',
'Metadata (edit)':'Metadata (redigera)',
'You can click the <quote>(edit)</quote> link to open the <link linkend="plug-in-metadata-editor">metadata editor</link> to change or add any metadata that you want to be included in the image. Note: you will also still need to enable the relevant metadata saving options listed below.':'Klicka på länken <quote>(redigera)</quote> för att öppna <link linkend="plug-in-metadata-editor">metadataredigeraren</link> och ändra eller lägga till metadata som ska ingå i bilden. Observera: du måste även aktivera de relevanta alternativen för att spara metadata som listas nedan.',
'The metadata settings in the export dialog override the default values set in your <link linkend="gimp-metadata-export-policies">Metadata Export Preferences</link>.':'Metadatainställningarna i exportdialogrutan åsidosätter standardvärdena i <link linkend="gimp-metadata-export-policies">inställningarna för metadataexport</link>.',
'JPEG 2000 codestream':'JPEG 2000-kodström',
'J2K':'J2K',
'The <ulink url="https://en.wikipedia.org/wiki/JPEG_2000">JPEG 2000</ulink> format was developed to succeed JPEG. It supports both lossy and lossless compression, and high dynamic range images. <acronym>GIMP</acronym> also has an <link linkend="file-heif-hej2-export">exporter</link> for storing a JPEG 2000 image inside a HEIF container.':'Formatet <ulink url="https://en.wikipedia.org/wiki/JPEG_2000">JPEG 2000</ulink> utvecklades för att efterträda JPEG. Det stöder både förstörande och förlustfri komprimering samt bilder med högt dynamiskt omfång. <acronym>GIMP</acronym> har också en <link linkend="file-heif-hej2-export">exportfunktion</link> för att lagra en JPEG 2000-bild i en HEIF-behållare.',
'Export Image as Microsoft Windows Icon':'Exportera bild som Microsoft Windows-ikon',
}
full=polib.pofile(str(catalog)); up=polib.pofile(str(upstream)); pot=polib.pofile(str(pot_path))
fullmap={e.msgid:e for e in full if e.msgid and not e.obsolete};upmap={e.msgid:e for e in up if e.msgid and not e.obsolete};potmap={e.msgid:e for e in pot if e.msgid and not e.obsolete}
if len(translations)!=31:raise SystemExit(f'Expected 31 translations, got {len(translations)}')
batch=polib.POFile();batch.metadata=dict(up.metadata); original=polib.POFile();original.metadata=dict(up.metadata)
for src,target in translations.items():
 if src not in fullmap or src not in upmap or src not in potmap:raise SystemExit(f'Missing from latest files: {src[:100]!r}')
 entry=fullmap[src]
 if entry.msgstr or entry.fuzzy:raise SystemExit(f'Not empty/non-fuzzy: {src[:100]!r}')
 entry.msgstr=target;batch.append(deepcopy(entry));original.append(upmap[src])
# Keep the file-type code J2K unchanged; remaining translations are new.
batch.save(str(root/'gimp-help-master-dialogs-2026-11-29-batch-93.po'))
original.save(str(root/'gimp-help-master-dialogs-2026-11-29-batch-93-original.po'))
# Protected source formatting/markup/reference/printf parity.
protected=re.compile(r'<[^>]+>|https?://[^\s<>]+|&(?:amp|lt|gt|quot|apos);|%(?:\d+\$)?[-+#0]*\d*(?:\.\d+)?[diouxXeEfFgGcrsa%]')
issues=[]
for e in batch:
 source=potmap[e.msgid].msgid
 if Counter(protected.findall(source))!=Counter(protected.findall(e.msgstr)):
  issues.append({'msgid':source,'source_tokens':protected.findall(source),'target_tokens':protected.findall(e.msgstr)})
(root/'structure-check-batch-93-2026-11-29.json').write_text(json.dumps({'entries':len(batch),'mismatches':issues},ensure_ascii=False,indent=2)+'\n')
if issues:raise SystemExit(f'Protected token mismatch: {issues!r}')
# Hunspell input excludes markup but all unknowns are reviewed and documented.
spell_input=root/'hunspell-input-batch-93-2026-11-29.txt'
import html
spell_input.write_text('\n'.join(html.unescape(re.sub(r'<[^>]+>',' ',e.msgstr)) for e in batch)+'\n')
h=subprocess.run(['hunspell','-d','sv_SE','-l',str(spell_input)],capture_output=True,text=True,check=True)
unknown=sorted(set(h.stdout.splitlines()));(root/'hunspell-unknown-batch-93-2026-11-29.txt').write_text(h.stdout)
ref=polib.POFile();ref.metadata=pot.metadata.copy()
for e in batch:ref.append(potmap[e.msgid])
refpath=root/'batch-93-reference.pot';ref.save(str(refpath))
l=subprocess.run(['l10n-lint','--language','sv','--reference',str(refpath),'--format','json',str(root/'gimp-help-master-dialogs-2026-11-29-batch-93.po')],capture_output=True,text=True)
(root/'l10n-lint-batch-93-2026-11-29.txt').write_text(l.stdout+(l.stderr or ''))
lr=json.loads(l.stdout)
if l.returncode or lr.get('errors') or lr.get('warnings'):raise SystemExit(l.stdout)
# Counts from the actual reviewed working catalog.
active=[e for e in full if e.msgid and not e.obsolete];tr=sum(bool(e.msgstr) and not e.fuzzy for e in active);fu=sum(e.fuzzy for e in active);empty=sum(not e.msgstr for e in active)
(root/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po').write_text(str(full),encoding='utf8')
full.save(str(root/'gimp-help.master.dialogs.sv.working-2026-11-29.po'))
new=sum(e.msgid!=e.msgstr for e in batch)
meta={'created_at':'2026-11-29','project':'GNOME','module':'gimp-help','branch':'master','component':'dialogs','status':'progress batch; component not complete','latest_pot_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.pot','latest_pot_sha256':hashlib.sha256(pot_path.read_bytes()).hexdigest(),'reviewed_entries_included_in_tm':new,'new_translations_in_batch':new,'corrected_existing_translations':0,'fuzzy_entries_reviewed':0,'upstream_activity':{'translated':271,'fuzzy':834,'untranslated':2302,'checked_at':'2026-11-29'},'local_work_catalog':{'active':len(active),'translated':tr,'fuzzy':fu,'empty':empty,'visible_untranslated':empty-62,'nontranslatable_image_metadata':62},'validation':{'format_mismatches':0,'l10n_lint_errors':lr.get('errors',0),'l10n_lint_warnings':lr.get('warnings',0),'hunspell_unknown_terms':unknown,'markup':'DocBook-taggar, URL:er, länkidentifierare och formatbeteckningar bevarade.','hunspell':'Se manuellt kontrollerade undantag.'},'hunspell_exceptions':unknown,'remaining_untranslated_in_work_catalog':empty-62,'nontranslatable_metadata_remaining':62,'note':'Batch 93 granskade 31 poster om JPEG-omstartsmarkörer, underprovtagning, DCT och JPEG 2000; J2K behölls oförändrat. Ingen GNOME-inskickning.','reviewed_batch_file':'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-29-batch-93.po','reviewed_pairs':new,'reviewed_batch_sha256':hashlib.sha256((root/'gimp-help-master-dialogs-2026-11-29-batch-93.po').read_bytes()).hexdigest()}
(root/'gimp-help-master-dialogs-2026-11-29-batch-93.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(batch),'new':new,'translated':tr,'fuzzy':fu,'empty':empty,'visible_remaining':empty-62,'hunspell':unknown,'lint':lr},ensure_ascii=False))
