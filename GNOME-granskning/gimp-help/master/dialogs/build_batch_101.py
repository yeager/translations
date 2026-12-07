from copy import deepcopy
from collections import Counter
from pathlib import Path
import hashlib, html, json, re, subprocess
import polib

root = Path(__file__).parent
catalog = root / 'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po'
upstream = root / 'source/gimp-help.master.dialogs.2026-11-29-before-batch-101.sv.po'
pot_path = root / 'source/gimp-help.master.dialogs.2026-11-29-before-batch-101.pot'
translations = {
    'Export Image as Microsoft Windows Cursor': 'Exportera bild som Microsoft Windows-muspekare',
    'cur': 'cur',
    'The Microsoft Windows Cursor Export dialog': 'Exportdialogrutan för Microsoft Windows-muspekare',
    'The <ulink url="https://en.wikipedia.org/wiki/ICO_(file_format)">Microsoft Windows Cursor</ulink> format is used on Windows for displaying non-animated cursors. It supports multiple cursor sizes and color depths.': 'Formatet <ulink url="https://en.wikipedia.org/wiki/ICO_(file_format)">Microsoft Windows-muspekare</ulink> används i Windows för att visa icke-animerade muspekare. Det stöder flera storlekar och färgdjup.',
    'A related format is the <link linkend="file-ico-export">Microsoft Windows Icon</link>. The export dialog shows all the cursors available. For each cursor size, there are several settings that can be changed.': 'Ett närbesläktat format är <link linkend="file-ico-export">Microsoft Windows-ikon</link>. Exportdialogrutan visar alla tillgängliga muspekare. För varje storlek finns flera inställningar att ändra.',
    'For each cursor size you can select in what format it should be saved. The available choices are:': 'För varje storlek på muspekare kan du välja i vilket format den ska sparas. Alternativen är:',
    'These values set the location of the hot spot for this cursor.': 'Värdena anger positionen för den aktiva punkten på muspekaren.',
    'C-Source': 'C-källkod',
    'The C-source export dialog allows you to export your image as a C source file that can be included in a program written in C.': 'I exportdialogrutan för C-källkod kan du exportera bilden som en C-källkodsfil som kan inkluderas i ett C-program.',
    'The name of the variable that will hold the image data.': 'Namnet på variabeln som ska innehålla bilddata.',
    'A comment that will be added to the image data.': 'En kommentar som läggs till bilddata.',
    'The <guilabel>Comment</guilabel> will only be exported to the C file when this setting is checked.': 'Kommentaren <guilabel>Kommentar</guilabel> exporteras till C-filen endast om den här inställningen är markerad.',
    'Use GLib types (guint8*)': 'Använd GLib-typer (guint8*)',
    'When checked GLib datatypes like <quote>guint8</quote> will be used. When unchecked, plain C datatypes will be used instead.': 'Om det här är markerat används GLib-datatyper som <quote>guint8</quote>. Annars används vanliga C-datatyper.',
    'Use macros instead of a struct': 'Använd makron i stället för en struktur',
    'When checked, macros will be used to define the image data. When unchecked, a struct will be used instead.': 'Om det här är markerat används makron för att definiera bilddata. Annars används en struktur.',
    'Use 1-bit Run-Length-Encoding': 'Använd 1-bitars skurlängdskodning',
    'GIMP_IMAGE_RUN_LENGTH_DECODE': 'GIMP_IMAGE_RUN_LENGTH_DECODE',
    'When checked, the image data will be encoded using Run-Length-Encoding compression. A function macro called <placeholder-1/> will be added to the source file that can be used to decode the image data.': 'Om det här är markerat kodas bilddata med skurlängdskodning. Ett funktionsmakro med namnet <placeholder-1/> läggs till i källfilen och kan användas för att avkoda bilddata.',
    'Save alpha channel (RGBA/RGB)': 'Spara alfakanal (RGBA/RGB)',
    'When checked, the image data will include the alpha channel.': 'Om det här är markerat innehåller bilddata även alfakanalen.',
    'Save as RGB565 (16-bit)': 'Spara som RGB565 (16-bitars)',
    'When checked, the image data will be saved in 16-bit RGB565 format, using only two bytes instead of three to store the image data.': 'Om det här är markerat sparas bilddata i 16-bitarsformatet RGB565. Då används bara två byte i stället för tre för att lagra bilddata.',
    'Colored HTML text': 'Färgkodad HTML-text',
    'The colored HTML text export dialog allows you to export your image as an html file where each pixel in the image is represented by text using the pixel color as background color. A similar exporter is <link linkend="file-html-table-export">HTML Table</link>.': 'I exportdialogrutan för färgkodad HTML-text kan du exportera bilden som en HTML-fil där varje bildpunkt återges som text med bildpunktens färg som bakgrundsfärg. En liknande exportfunktion är <link linkend="file-html-table-export">HTML-tabell</link>.',
    'You can export your image in this format when you choose the <quote>.html</quote> or <quote>.xhtml</quote> extension, or explicitly choose <quote>Colored HTML text</quote> as file type in the export dialog.': 'Du kan exportera bilden i det här formatet genom att välja filändelsen <quote>.html</quote> eller <quote>.xhtml</quote>, eller uttryckligen välja <quote>Färgkodad HTML-text</quote> som filtyp i exportdialogrutan.',
    'Characters': 'Tecken',
    'The characters to use for each pixel.': 'Tecknen som ska användas för varje bildpunkt.',
    'Read characters from file': 'Läs in tecken från fil',
    'If checked, the characters to use for each pixel will be read from a file.': 'Om det här är markerat läses tecknen som ska användas för varje bildpunkt in från en fil.',
    'The name of the file with the characters to use can be specified here. The button can be used to use a file browser to select the file.': 'Här kan du ange filnamnet som innehåller tecknen. Med knappen öppnar du filhanteraren och väljer en fil.',
}

full = polib.pofile(str(catalog))
up = polib.pofile(str(upstream))
pot = polib.pofile(str(pot_path))
fm = {e.msgid: e for e in full if e.msgid and not e.obsolete}
um = {e.msgid: e for e in up if e.msgid and not e.obsolete}
pm = {e.msgid: e for e in pot if e.msgid and not e.obsolete}
if len(translations) != 31:
    raise SystemExit(f'Expected 31 translations, got {len(translations)}')
for source, target in translations.items():
    if source not in fm or source not in um or source not in pm:
        raise SystemExit(f'Missing source: {source[:100]}')
    e = fm[source]
    if e.msgstr or e.fuzzy:
        raise SystemExit(f'Already filled: {source[:100]}')

batch = polib.POFile(); batch.metadata = up.metadata.copy()
original = polib.POFile(); original.metadata = up.metadata.copy()
for source, target in translations.items():
    e = fm[source]; e.msgstr = target
    batch.append(deepcopy(e)); original.append(um[source])

base = 'gimp-help-master-dialogs-2026-11-29-batch-101'
batch_path = root / f'{base}.po'
batch.save(str(batch_path))
original.save(str(root / f'{base}-original.po'))

protection = re.compile(r'<[^>]+>|https?://[^\s<>]+|&(?:amp|lt|gt|quot|apos);|%(?:\d+\$)?[-+#0]*\d*(?:\.\d+)?[diouxXeEfFgGcrsa%]|GIMP_IMAGE_RUN_LENGTH_DECODE|guint8\*|RGBA/RGB|RGB565|KiSS|KISS CEL|\.(?:html|xhtml)|(?<![\w-])(?:GLib|HTML|XHTML|CSS|C|cur)(?![\w])',re.I)
errors=[]
for e in batch:
    src=pm[e.msgid].msgid
    a=Counter(protection.findall(src)); b=Counter(protection.findall(e.msgstr))
    a=Counter(x.casefold() if x.startswith('.') or x.casefold() in {'glib','html','xhtml','css'} else x for x,n in a.items() for _ in range(n))
    b=Counter(x.casefold() if x.startswith('.') or x.casefold() in {'glib','html','xhtml','css'} else x for x,n in b.items() for _ in range(n))
    if a != b: errors.append({'msgid':e.msgid,'source_tokens':dict(a),'target_tokens':dict(b)})
if errors: raise SystemExit('Protected token mismatch: '+json.dumps(errors,ensure_ascii=False))
(root / 'structure-check-batch-101-2026-11-29.json').write_text(json.dumps({'entries':len(batch),'mismatches':errors},ensure_ascii=False,indent=2)+'\n')

reference = polib.POFile(); reference.metadata = pot.metadata.copy()
for e in batch: reference.append(pm[e.msgid])
ref = root / 'batch-101-reference.pot'; reference.save(str(ref))
lint = subprocess.run(['l10n-lint','--language','sv','--reference',str(ref),'--format','json',str(batch_path)],capture_output=True,text=True)
(root / 'l10n-lint-batch-101-2026-11-29.txt').write_text(lint.stdout+(lint.stderr or ''),encoding='utf-8')
if lint.returncode: raise SystemExit(lint.stdout+lint.stderr)
report = json.loads(lint.stdout)
if report.get('errors') or report.get('warnings'): raise SystemExit(lint.stdout)

hunspell_input = root / 'hunspell-input-batch-101-2026-11-29.txt'
hunspell_input.write_text('\n'.join(html.unescape(re.sub(r'<[^>]+>',' ',e.msgstr)) for e in batch)+'\n',encoding='utf-8')
h = subprocess.run(['hunspell','-d','sv_SE','-l',str(hunspell_input)],capture_output=True,text=True,check=True)
unknown = sorted(set(h.stdout.splitlines()))
(root / 'hunspell-unknown-batch-101-2026-11-29.txt').write_text(h.stdout,encoding='utf-8')

active=[e for e in full if e.msgid and not e.obsolete]
translated=sum(bool(e.msgstr) and not e.fuzzy for e in active); fuzzy=sum(e.fuzzy for e in active); empty=sum(not e.msgstr for e in active)
full.save(str(catalog)); full.save(str(root/'gimp-help.master.dialogs.sv.working-2026-11-29.po'))
(root/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po').write_text(str(full),encoding='utf-8')
new=sum(e.msgid != e.msgstr for e in batch)
meta={
 'created_at':'2026-11-29','project':'GNOME','module':'gimp-help','branch':'master','component':'dialogs','status':'progress batch; component not complete',
 'latest_pot_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.pot','latest_pot_sha256':hashlib.sha256(pot_path.read_bytes()).hexdigest(),
 'reviewed_entries_included_in_tm':new,'new_translations_in_batch':new,'entries_filled_in_batch':len(batch),'corrected_existing_translations':0,'fuzzy_entries_reviewed':0,
 'upstream_activity':{'translated':271,'fuzzy':834,'untranslated':2302,'checked_at':'2026-11-29'},
 'local_work_catalog':{'active':len(active),'translated':translated,'fuzzy':fuzzy,'empty':empty,'visible_untranslated':empty-62,'nontranslatable_image_metadata':62},
 'validation':{'format_mismatches':0,'l10n_lint_errors':report.get('errors',0),'l10n_lint_warnings':report.get('warnings',0),'hunspell_unknown_terms':unknown,'markup':'DocBook tags, URL, placeholder, filename extensions, and technical identifiers preserved.','hunspell':'Flaggningar dokumenteras för manuell bedömning.'},
 'hunspell_exceptions':unknown,'remaining_untranslated_in_work_catalog':empty-62,'nontranslatable_metadata_remaining':62,
 'note':'Batch 101 granskade 31 poster om Microsoft Windows-muspekare, C-källkod och färgad HTML-export. Filformatidentifieraren cur och C-makrot GIMP_IMAGE_RUN_LENGTH_DECODE bevarades. Ingen GNOME-inskickning.',
 'reviewed_batch_file':f'reviews/gnome-progress/{base}.po','reviewed_pairs':new,'reviewed_batch_sha256':hashlib.sha256(batch_path.read_bytes()).hexdigest()
}
(root/f'{base}.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'reviewed':len(batch),'new':new,'translated':translated,'fuzzy':fuzzy,'empty':empty,'visible_remaining':empty-62,'hunspell':unknown,'lint':report},ensure_ascii=False))
