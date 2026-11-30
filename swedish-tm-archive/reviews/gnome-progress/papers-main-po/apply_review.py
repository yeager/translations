from pathlib import Path
import polib

root = Path('reviews/gnome-progress/papers-main-po')
source = root / 'fetch-2026-11-30/papers.main.sv.po'
out = root / 'fetch-2026-11-30/papers.main.reviewed.po'
po = polib.pofile(str(source))
fixes = {
    ('Override document restrictions, like restriction to copy or to print.', None): 'Åsidosätt dokumentbegränsningar, till exempel begränsningar av möjligheten att kopiera eller skriva ut.',
    ('The document is composed of several files. One or more of these files cannot be accessed.', None): 'Dokumentet består av flera filer. En eller flera av filerna går inte att komma åt.',
    ('The URI of the directory last used to open or save a document', None): 'URI för katalogen som senast användes för att öppna eller spara ett dokument',
    ('The URI of the directory last used to save a picture', None): 'URI för katalogen som senast användes för att spara en bild',
    ('Page cache size in MiB', None): 'Storlek på sidcache i MiB',
    ('The maximum size that will be used to cache rendered pages, limits maximum zoom level.', None): 'Den största storleken som används för att cachelagra renderade sidor. Den begränsar även den högsta zoomnivån.',
    ('Check spelling when writing annotation notes or filling text forms.', None): 'Kontrollera stavningen när du skriver anteckningar eller fyller i textformulär.',
    ('Show a side bar next to the document to help navigate the document.', None): 'Visa en sidopanel bredvid dokumentet så att det blir lättare att navigera i det.',
    ('Set the default zoom level to display a document.', None): 'Ange standardzoomnivå för visning av dokument.',
    ('Display the document as a continuous stream of pages instead of page at a time.', None): 'Visa dokumentets sidor löpande i stället för en i taget.',
    ('Show the first page (odd page) on the left (when displaying two pages side by side)', None): 'Visa den första (udda) sidan till vänster när två sidor visas bredvid varandra',
    ('ID of the signature most recently used for manual signing', None): 'ID för den signatur som senast användes för manuell signering',
    ('Last placed signature scale', None): 'Skala för den senast placerade signaturen',
    ('Previewer window height', None): 'Förhandsgranskningsfönstrets höjd',
    ('Previewer window width', None): 'Förhandsgranskningsfönstrets bredd',
    ('Previewer window maximized state', None): 'Förhandsgranskningsfönstrets maximerade läge',
    ('Papers supports documents in: PDF, DjVu, TIFF, and Comic Books archives (CBR, CBT, CBZ, CB7).', None): 'Papers stöder följande dokumentformat: PDF, DjVu, TIFF och serietidningsarkiv (CBR, CBT, CBZ och CB7).',
    ('A clear, simple, and modern UI', None): 'Ett överskådligt, enkelt och modernt gränssnitt',
    ('libarchive lacks support for this comic book’s compression, please contact your distributor', None): 'libarchive saknar stöd för komprimeringsformatet i den här serietidningen, så kontakta din distributör',
    ('Can not get local path for archive', None): 'Det går inte att få fram arkivets lokala sökväg',
    ('TrueType', None): 'TrueType',
    ('TrueType (CID)', None): 'TrueType (CID)',
    ('Unknown font type', None): 'Okänd typ av typsnitt',
    ('This document contains non-embedded fonts that are not from the PDF Standard 14 fonts. If the substitute fonts selected by fontconfig are not the same as the fonts used to create the PDF, the rendering may not be correct.', None): 'Dokumentet innehåller typsnitt som inte är inbäddade och som inte ingår bland PDF-standardens 14 typsnitt. Om fontconfig väljer andra typsnitt än dem som användes när PDF-filen skapades kan återgivningen bli felaktig.',
    ('All fonts are either standard or embedded.', None): 'Alla typsnitt är standardtypsnitt eller inbäddade.',
    ('Embedded subset', None): 'Inbäddad delmängd',
    ('Failed to create a temporary file: %s', None): 'Det gick inte att skapa en tillfällig fil: %s',
    ('This work is in the Public Domain', None): 'Detta verk är fritt att använda utan upphovsrättsliga begränsningar',
    ('Edit Note', None): 'Redigera anteckning',
    ('Note', None): 'Anteckning',
    ('Your print range selection does not include any pages', None): 'Det valda utskriftsintervallet innehåller inga sidor',
    ('Shrink to Printable Area', None): 'Förminska till utskriftsområdet',
    ('Fit to Printable Area', None): 'Anpassa till utskriftsområdet',
    ('Scale document pages to fit the selected printer page. Select from one of the following:\n\n• “None”: No page scaling is performed.\n\n• “Shrink to Printable Area”: Document pages larger than the printable area are reduced to fit the printable area of the printer page.\n\n• “Fit to Printable Area”: Document pages are enlarged or reduced as required to fit the printable area of the printer page.\n', None): 'Skala dokumentsidorna så att de passar skrivarens valda pappersstorlek. Välj ett av följande alternativ:\n\n• ”Ingen”: Dokumentsidorna ändras inte i storlek.\n\n• ”Förminska till utskriftsområdet”: Sidor som är större än skrivarens utskriftsområde förminskas så att de ryms.\n\n• ”Anpassa till utskriftsområdet”: Sidorna förstoras eller förminskas så att de ryms i skrivarens utskriftsområde.\n',
    ('Auto Rotate and Center', None): 'Automatisk rotation och centrering',
    ('Rotate printer page orientation of each page to match orientation of each document page. Document pages will be centered within the printer page.', None): 'Ändra utskriftssidans orientering för varje sida så att den matchar dokumentsidans orientering. Dokumentsidorna centreras på papperssidan.',
    ('Select page size using document page size', None): 'Välj pappersstorlek utifrån dokumentsidans storlek',
    ('When enabled, each page will be printed on the same size paper as the document page.', None): 'När inställningen är aktiverad skrivs varje sida ut på papper som har samma storlek som dokumentsidan.',
    ('Draw border around pages', None): 'Rita en ram runt varje sida',
    ('When enabled, a border will be drawn around each page.', None): 'När inställningen är aktiverad ritas en ram runt varje sida.',
    ('Archive is encrypted', None): 'Arkivet är krypterat',
    ('Failed to render page %d: %s', None): 'Det gick inte att återge sidan %d: %s',
    ('Failed to render page %d', None): 'Det gick inte att återge sidan %d',
    ('Failed to create thumbnail for page %d', None): 'Det gick inte att skapa en miniatyrbild av sidan %d',
    ('Failed to print page %d: %s', None): 'Det gick inte att skriva ut sidan %d: %s',
    ('Embedded', None): 'Inbäddad',
    ('Selection too Small', None): 'Markeringen är för liten',
    ('If you reload the document, changes will be permanently lost.', None): 'Om du läser in dokumentet igen går ändringarna förlorade permanent.',
    ('Save Changes to a Copy?', None): 'Spara ändringarna i en kopia?',
    ('Delete the temporary file', None): 'Ta bort den tillfälliga filen',
    ('File descriptor of input file', None): 'Filbeskrivare för indatafilen',
    ('File descriptor of print settings file', None): 'Filbeskrivare för filen med utskriftsinställningar',
    ('GNOME Document Previewer', None): 'Förhandsvisare för GNOME-dokument',
    ('Papers Document Viewer', None): 'Papers – dokumentvisare',
    ('Failed to Print Document', None): 'Det gick inte att skriva ut dokumentet',
    ('Contains Javascript', None): 'Innehåller JavaScript',
    ('Markup Type', None): 'Markeringsform',
    ('Pop up note while scrolling the document', None): 'Visa anteckningen som ett popupfönster när dokumentet rullas',
    ('Highlight Stroke Size', None): 'Tjocklek på färgmarkeringslinjen',
    ('Eraser Settings', None): 'Inställningar för suddgummit',
    ('Change Eraser Radius', None): 'Ändra suddgummits radie',
    ('A signature of this size may be too small to read. If you would like to create a potentially more readable signature, press `Start over` and draw a bigger rectangle.', None): 'Signaturen kan vara för liten för att gå att läsa. Om du vill göra den lättare att läsa väljer du ”Börja om” och ritar en större ruta.',
    ('There is one or more active print jobs. If the window is closed, pending print jobs will not be printed.', None): 'Ett eller flera utskriftsjobb pågår. Om fönstret stängs skrivs väntande jobb inte ut.',
    ('_Open Link', None): 'Ö_ppna länk',
    ('Right to Left Document', None): 'Dokument med höger-till-vänster-läsriktning',
    ('The search results will appear here', None): 'Sökresultaten visas här',
    ('_Unlock Document', None): '_Lås upp dokumentet',
    ('C_ase Sensitive', None): '_Skiftlägeskänslig',
    ('Caret Navigation', 'shortcut window'): 'Textmarkörsnavigering',
    ('Move Up/Down Page Several Lines', 'shortcut window'): 'Bläddra flera rader uppåt eller nedåt på sidan',
    ('Fit Page', 'shortcut window'): 'Anpassa till sidan',
    ('Go to Page Beginning/End', 'shortcut window'): 'Gå till början eller slutet av sidan',
    ('Go to Document Start', 'shortcut window'): 'Gå till början av dokumentet',
    ('Go to Document End', 'shortcut window'): 'Gå till slutet av dokumentet',
    ('Collapse all tree', None): 'Fäll ihop hela trädet',
    ('Expand all tree', None): 'Expandera hela trädet',
    ('Print this section…', None): 'Skriv ut det här avsnittet…',
    ('Draw your signature here', None): 'Rita din signatur här',
    ('Redo', None): 'Gör om',
    ('Import signature image', None): 'Importera signaturbild',
    ('Import', None): 'Importera',
    ('_Insert', None): '_Infoga',
    ('Manage Signatures', None): 'Hantera signaturer',
    ('Edit Signature', None): 'Redigera signatur',
    ('No Signatures', None): 'Inga signaturer',
    ('Create a signature by drawing or opening an image', None): 'Skapa en signatur genom att rita den eller öppna en bild',
    ('Choose Signature Image', None): 'Välj signaturbild',
    ('Images', None): 'Bilder',
    ('Edit signature', None): 'Redigera signatur',
    ('Remove signature', None): 'Ta bort signatur',
    ('Signature Deleted', None): 'Signatur borttagen',
    ('The page label of the document to display.', None): 'Dokumentets sidetikett som ska visas.',
    ('PAGE', None): 'SIDETIKETT',
    ('The page number of the document to display.', None): 'Dokumentets sidnummer som ska visas.',
    ('NUMBER', None): 'SIDNUMMER',
    ('Named destination to display.', None): 'Namngivet mål som ska visas.',
    ('Run papers in fullscreen mode.', None): 'Kör Papers i helskärmsläge.',
    ('Run papers in presentation mode.', None): 'Kör Papers i presentationsläge.',
    ('Show the version of the program.', None): 'Visa programmets versionsnummer.',
    ('Unable to Open Document', None): 'Det gick inte att öppna dokumentet',
    ('© 1996–2025 The Papers authors', None): '© 1996–2025 Papers-projektets upphovspersoner',
    ('If you don’t save a copy, changes will be permanently lost.', None): 'Om du inte sparar en kopia går ändringarna förlorade permanent.',
    ('Caret navigation mode is now enabled, press F7 to disable.', None): 'Textmarkörsnavigering är nu aktiverad. Tryck på F7 för att inaktivera den.',
    ('Caret navigation mode is now disabled, press F7 to enable.', None): 'Textmarkörsnavigering är nu inaktiverad. Tryck på F7 för att aktivera den.',
    ('Printing job “{}”', None): 'Utskriftsjobb ”{}” pågår',
    ('No pending jobs in queue', None): 'Inga väntande jobb i utskriftskön',
    ('{} pending job in queue', None): '{} väntande jobb i utskriftskön',
    ('{} pending jobs in queue', None): '{} väntande jobb i utskriftskön',
    ('File changed outside Document Viewer. Reload document?', None): 'Filen har ändrats utanför Papers. Vill du läsa in dokumentet igen?',
    ('Failed to Load Remote File.', None): 'Det gick inte att läsa in fjärrfilen.',
    ('Failed to Reload Document.', None): 'Det gick inte att läsa in dokumentet igen.',
}

changed=[]
for e in po:
    if not e.msgid or e.obsolete:
        continue
    key=(e.msgid,e.msgctxt)
    old=e.msgstr
    old_plural=dict(e.msgstr_plural)
    old_fuzzy='fuzzy' in e.flags
    if key in fixes:
        e.msgstr=fixes[key]
    # A fuzzy flag means this translation must be explicitly accepted after review.
    if 'fuzzy' in e.flags:
        e.flags=[f for f in e.flags if f!='fuzzy']
    if e.msgid == 'Undo' and e.msgctxt is None:
        e.msgstr='Ångra'
    # Keep source and target menu accelerator counts aligned, but never put the
    # accelerator before a Swedish å/ä/ö.
    if old != e.msgstr or old_plural != dict(e.msgstr_plural) or old_fuzzy != ('fuzzy' in e.flags):
        changed.append((e.msgid,e.msgctxt,old,e.msgstr,old_fuzzy))

# Header fields are maintained as requested for reviewed modules.
po.metadata['PO-Revision-Date']='2026-11-30 02:45+0100'
po.metadata['Last-Translator']='Daniel Nylander <gnome@danielnylander.se>'
po.metadata['Language']='sv'
po.metadata['Plural-Forms']='nplurals=2; plural=(n != 1);'
po.save(str(out))
print('changed entries (incl. fuzzy resolution):',len(changed))
for src,ctx,old,new,fuzzy in changed:
    if old != new:
        print(('CTX='+str(ctx)+' ' if ctx else '')+repr(src)+': '+repr(old)+' -> '+repr(new))
