from datetime import datetime
from zoneinfo import ZoneInfo
import polib

base = 'reviews/gnome-progress/gedit-main-po/fetch-2026-11-30'
p = polib.pofile(f'{base}/gedit.main.sv.po', check_for_duplicates=True)
changes = {
    'The gedit team': 'Teamet bakom gedit',
    'File Browser Panel': 'Panel för filbläddring',
    'Open history menu': 'Öppna menyn Historik',
    'U_ncomment Code': 'Ta bort _kommentar från kod',
    'Main authors:': 'Huvudsakliga upphovspersoner:',
    'Many thanks also to:': 'Stort tack också till:',
    'gedit is a general-purpose text editor. It is easy to learn and comfortable to use.': 'gedit är en textredigerare för allmänt bruk som är lätt att lära sig och smidig att använda.',
    'Its development started in 1998 and is multi-platform. It is best known on Linux, as part of the GNOME desktop environment community.': 'Utvecklingen startade 1998, och gedit finns för flera plattformar. Programmet är mest känt som en del av GNOME-skrivbordsmiljön på Linux.',
    'Use cases range from writing simple notes and documents, editing configuration files, all the way up to software development by enabling more advanced features thanks to its powerful plugin system.': 'Använd gedit till allt från enkla anteckningar och dokument till konfigurationsfiler och programutveckling. Det kraftfulla insticksmodulsystemet ger stöd för mer avancerade funktioner.',
    'gedit is an easy-to-learn and general-purpose text editor': 'gedit är en lättlärd textredigerare för allmänt bruk',
    'Whether to use the system’s default fixed width font for editing text instead of a font specific to gedit. If this option is turned off, then the font named in the “Editor Font” option will be used instead of the system font.': 'Om gedit ska använda systemets standardtypsnitt med fast bredd för textredigering i stället för ett gedit-specifikt typsnitt. Om alternativet inaktiveras används typsnittet som anges under ”Redigerartypsnitt” i stället för systemtypsnittet.',
    'A custom font that will be used for the editing area. This will only take effect if the “Use Default Font” option is turned off.': 'Ett anpassat typsnitt för redigeringsytan. Det används bara om alternativet ”Använd standardtypsnitt” är inaktiverat.',
    'The ID of a libgedit-gtksourceview style scheme used to color the main text area when the application has a light theme applied.': 'ID för ett libgedit-gtksourceview-stilschema som anger färgerna i huvudtextområdet när programmet använder ett ljust tema.',
    'The ID of a libgedit-gtksourceview style scheme used to color the main text area when the application has a dark theme applied.': 'ID för ett libgedit-gtksourceview-stilschema som anger färgerna i huvudtextområdet när programmet använder ett mörkt tema.',
    'Whether gedit should create backup copies for the files it saves.': 'Om gedit ska skapa säkerhetskopior av filerna när de sparas.',
    'Whether gedit should automatically save modified files after a time interval. You can set the time interval with the “Autosave Interval” option.': 'Om gedit automatiskt ska spara ändrade filer med jämna mellanrum. Intervallet ställs in med alternativet ”Intervall för automatiskt sparande”.',
    'Number of minutes after which gedit will automatically save modified files. This will only take effect if the “Autosave” option is turned on.': 'Antal minuter mellan automatiska sparningar av ändrade filer. Gäller bara om alternativet ”Spara automatiskt” är aktiverat.',
    'Maximum number of actions that gedit will be able to undo or redo. Use “-1” for unlimited number of actions.': 'Högsta antal åtgärder som gedit kan ångra eller göra om. Ange ”-1” för obegränsat antal åtgärder.',
    'Specifies how to wrap long lines in the editing area. Use “none” for no wrapping, “word” for wrapping at word boundaries, and “char” for wrapping at individual character boundaries. Note that the values are case-sensitive, so make sure they appear exactly as mentioned here.': 'Anger hur långa rader ska radbrytas i redigeringsytan. Använd ”none” för ingen radbrytning, ”word” för radbrytning vid ordgränser och ”char” för radbrytning vid teckengränser. Värdena är skiftlägeskänsliga och måste skrivas exakt som här.',
    'Last split mode choice for line wrapping mode': 'Senast valda radbrytningsmetod',
    'Specifies the last split mode used with line wrapping mode, so that when wrapping mode is off we still remember the split mode choice. Use “word” for wrapping at word boundaries, and “char” for wrapping at individual character boundaries.': 'Anger den senast använda radbrytningsmetoden, så att valet finns kvar även när radbrytning är avstängd. Använd ”word” för radbrytning vid ordgränser och ”char” för radbrytning vid teckengränser.',
    'Specifies the number of spaces that should be displayed instead of Tab characters.': 'Anger hur många blanksteg som ska visas för varje tabulatortecken.',
    'Whether gedit should insert spaces instead of tabs.': 'Om gedit ska infoga blanksteg i stället för tabulatortecken.',
    'Automatic indent': 'Automatisk indragning',
    'Whether gedit should enable automatic indentation.': 'Om gedit ska lägga in indrag automatiskt.',
    'Whether gedit should display line numbers in the editing area.': 'Om gedit ska visa radnummer i redigeringsytan.',
    'Whether gedit should highlight the current line.': 'Om gedit ska färgmarkera den aktuella raden.',
    'Whether gedit should highlight matching brackets.': 'Om gedit ska färgmarkera matchande parenteser.',
    'Whether gedit should display the right margin in the editing area.': 'Om gedit ska visa högermarginalen i redigeringsytan.',
    'Specifies how the cursor moves when the HOME and END keys are pressed. Use “disabled” to always move at the start/end of the line, “after” to move to the start/end of the line the first time the keys are pressed and to the start/end of the text ignoring whitespaces the second time the keys are pressed, “before” to move to the start/end of the text before moving to the start/end of the line and “always” to always move to the start/end of the text instead of the start/end of the line.': 'Anger hur markören flyttas när tangenterna HOME och END trycks ned. Använd ”disabled” för att alltid flytta till radens början eller slut. Med ”after” flyttas markören till radens början eller slut första gången och till textens början eller slut, förbi blanktecken, andra gången. Med ”before” flyttas markören först till textens början eller slut och sedan till radens. Med ”always” flyttas markören alltid till textens början eller slut i stället för till radens.',
    'Whether gedit should restore the previous cursor position when a file is loaded.': 'Om gedit ska återställa markörens tidigare position när en fil öppnas.',
    'Whether gedit should enable syntax highlighting.': 'Om gedit ska aktivera syntaxmarkering.',
    'Whether gedit should highlight all the occurrences of the searched text.': 'Om gedit ska färgmarkera alla träffar på den sökta texten.',
    'Ensure Trailing Newline': 'Säkerställ avslutande radbrytning',
    'Whether gedit will ensure that documents always end with a trailing newline.': 'Om gedit ska se till att dokument alltid avslutas med en radbrytning.',
    'The limit on the number of bytes to read when loading a document.': 'Högsta antal byte som läses in när ett dokument öppnas.',
    'Specifies when to show the notebook tabs. Use “never” to never show the tabs, “always” to always show the tabs, and “auto” to show the tabs only when there is more than one tab. Note that the values are case-sensitive, so make sure they appear exactly as mentioned here.': 'Anger när flikarna ska visas. Använd ”never” för att aldrig visa dem, ”always” för att alltid visa dem och ”auto” för att bara visa dem när det finns flera flikar. Värdena är skiftlägeskänsliga och måste skrivas exakt som här.',
    'Whether the status bar at the bottom of editing windows should be visible.': 'Om statusraden längst ned i redigeringsfönstren ska visas.',
    'Whether the side panel at the left of editing windows should be visible.': 'Om sidopanelen till vänster i redigeringsfönstren ska visas.',
    'Whether gedit should print syntax highlighting when printing documents.': 'Om gedit ska skriva ut syntaxmarkering när dokument skrivs ut.',
    'Print Header': 'Skriv ut sidhuvud',
    'Whether gedit should include a document header when printing documents.': 'Om gedit ska lägga till ett sidhuvud när dokument skrivs ut.',
    'Specifies how to wrap long lines for printing. Use “none” for no wrapping, “word” for wrapping at word boundaries, and “char” for wrapping at individual character boundaries. Note that the values are case-sensitive, so make sure they appear exactly as mentioned here.': 'Anger hur långa rader ska radbrytas vid utskrift. Använd ”none” för ingen radbrytning, ”word” för radbrytning vid ordgränser och ”char” för radbrytning vid teckengränser. Värdena är skiftlägeskänsliga och måste skrivas exakt som här.',
    'Body Font for Printing': 'Typsnitt för dokumenttext vid utskrift',
    'Specifies the font to use for a document’s body when printing documents.': 'Anger vilket typsnitt som ska användas för dokumenttext vid utskrift.',
    'Header Font for Printing': 'Sidhuvudets typsnitt vid utskrift',
    'Specifies the font to use for page headers when printing a document. This will only take effect if the “Print Header” option is turned on.': 'Anger vilket typsnitt som ska användas för sidhuvuden vid utskrift. Gäller bara om alternativet ”Skriv ut sidhuvud” är aktiverat.',
    'List of candidate encodings shown in the Character Encoding menu in the open/save file chooser. “CURRENT” represents the current locale encoding. Only recognized encodings are used. The default value is the empty list, in which case gedit will choose good defaults depending on the country and language.': 'Lista över möjliga teckenkodningar i menyn Teckenkodning i filväljaren för att öppna eller spara filer. ”CURRENT” står för kodningen för den aktuella lokalen. Endast kodningar som känns igen används. Standardvärdet är en tom lista; då väljer gedit lämpliga standardvärden utifrån land och språk.',
    'You can also choose another character encoding and try again.': 'Du kan också välja en annan teckenkodning och försöka igen.',
    '“%s:” locations are not supported.': 'Platsadresser av typen ”%s:” stöds inte.',
    'The location of the file cannot be accessed.': 'Det går inte att komma åt filen.',
    'Hostname “%s” not known.': 'Värdnamnet ”%s” kunde inte hittas.',
    'The number of followed links is limited and the actual file could not be found within this limit.': 'Antalet länkar som följs är begränsat, och filen hittades inte inom den gränsen.',
    'The file you opened has some invalid characters. If you continue editing this file you could corrupt this document.': 'Filen innehåller ogiltiga tecken. Om du fortsätter att redigera den kan dokumentet skadas.',
    'Cannot handle this location in write mode. Please check that you typed the location correctly and try again.': 'Det går inte att använda den här platsen i skrivläge. Kontrollera att du har angett den rätt och försök igen.',
    'You do not have the permissions necessary to save the file. Please check that you typed the location correctly and try again.': 'Du saknar behörighet att spara filen. Kontrollera att du har angett platsen rätt och försök igen.',
    'There is not enough disk space to save the file. Please free some disk space and try again.': 'Det finns inte tillräckligt med diskutrymme för att spara filen. Frigör utrymme och försök igen.',
    'You are trying to save the file on a read-only disk. Please check that you typed the location correctly and try again.': 'Du försöker spara filen på en skrivskyddad disk. Kontrollera att du har angett platsen rätt och försök igen.',
    'The disk where you are trying to save the file has a limitation on length of the file names. Please use a shorter name.': 'Disken begränsar hur långa filnamn får vara. Använd ett kortare namn.',
    'Note that plugins will not be affected.': 'Observera att insticksmodulerna inte påverkas.',
    'Rendering page %d of %d…': 'Återger sidan %d av %d…',
    'Error saving file %s': 'Det gick inte att spara filen %s',
    'There are unsaved documents': 'Det finns osparade dokument',
    'Save all the documents': 'Spara alla dokument',
    'Close all the documents': 'Stäng alla dokument',
    'Reopen the most recently closed document': 'Öppna det senast stängda dokumentet igen',
    'Switch to the first — ninth document': 'Växla till dokument 1–9',
    '_Revert': 'Åter_ställ',
    '_Reset': 'Åte_rställ',
    '_Reset All': 'Återställ _alla',
    '_Reset All…': 'Återställ _alla…',
    '_Open': 'Ö_ppna',
    '_Undo': 'Å_ngra',
    'Overwrite _Mode': 'Överskrivnings_läge',
    'Find Ne_xt': 'Sök _nästa',
    '_Restore Default Fonts': 'Återställ _standardtypsnitt',
    '_Open in Terminal': 'Öppna i _terminal',
    'Fullscreen on / off': 'Helskärmsläge av/på',
    'Find the next match': 'Sök nästa träff',
    'Find the previous match': 'Sök föregående träff',
    'Move to the beginning of the current line': 'Gå till början av den aktuella raden',
    'Move to the end of the current line': 'Gå till slutet av den aktuella raden',
    'Move viewport up within the file': 'Flytta visningsområdet uppåt i filen',
    'Move viewport down within the file': 'Flytta visningsområdet nedåt i filen',
    'Move viewport to end of file': 'Flytta visningsområdet till filens slut',
    'Move viewport to beginning of file': 'Flytta visningsområdet till filens början',
    'Toggle insert / overwrite': 'Växla mellan infognings- och överskrivningsläge',
    'Toggle cursor visibility': 'Visa eller dölj markören',
    'Increment number at cursor': 'Öka talet vid markören',
    'Decrement number at cursor': 'Minska talet vid markören',
    'Page total': 'Sidantal',
    'Zoom to fit the whole page': 'Zooma så att hela sidan får plats',
    'The preview of a page in the document to be printed': 'Förhandsvisning av sidan som ska skrivas ut',
    'Report the number of words, lines and characters in a document.': 'Rapporterar antalet ord, rader och tecken i ett dokument.',
    'If you don’t save, changes from the last hour will be permanently lost.': 'Om du inte sparar går ändringarna från den senaste timmen förlorade permanent.',
    'Changes made to the document in the last hour will be permanently lost.': 'Ändringar som gjorts i dokumentet under den senaste timmen går förlorade.',
    'Draw Spaces': 'Visa blanktecken',
    'Draw spaces and tabs.': 'Visa blanksteg och tabulatortecken.',
    'An error occurred while creating a new directory': 'Ett fel uppstod när en ny katalog skulle skapas',
    'An error occurred while creating a new file': 'Ett fel uppstod när en ny fil skulle skapas',
    'An error occurred while renaming a file or directory': 'Ett fel uppstod när en fil eller katalog skulle byta namn',
    'An error occurred while deleting a file or directory': 'Ett fel uppstod när en fil eller katalog skulle tas bort',
    'An error occurred while opening a directory in the file manager': 'Ett fel uppstod när katalogen skulle öppnas i filhanteraren',
    'An error occurred while setting a root directory': 'Ett fel uppstod när rotkatalogen skulle anges',
    'An error occurred while loading a directory': 'Ett fel uppstod när en katalog lästes in',
    'Cannot move file to trash, do you\nwant to delete permanently?': 'Det går inte att flytta filen till papperskorgen.\nVill du ta bort den permanent?',
    'The renamed file is currently filtered out. You need to adjust your filter settings to make the file visible': 'Filen med det nya namnet filtreras bort. Justera filterinställningarna för att visa den',
    'The new file is currently filtered out. You need to adjust your filter settings to make the file visible': 'Den nya filen filtreras bort. Justera filterinställningarna för att visa den',
    'The new directory is currently filtered out. You need to adjust your filter settings to make the directory visible': 'Den nya katalogen filtreras bort. Justera filterinställningarna för att visa den',
    'No mount object for mounted volume: %s': 'Det saknas ett monteringsobjekt för den monterade volymen: %s',
    'Open the tree view when the file browser plugin gets loaded instead of the bookmarks view': 'Öppna trädvyn i stället för bokmärkesvyn när filbläddrarens insticksmodul läses in',
    'The file browser root directory to use when loading the file browser plugin and onload/tree_view is TRUE.': 'Filbläddrarens rotkatalog som används när insticksmodulen läses in och onload/tree_view är TRUE.',
    'The file browser virtual root directory to use when loading the file browser plugin when onload/tree_view is TRUE. The virtual root must always be below the actual root.': 'Filbläddrarens virtuella rotkatalog som används när insticksmodulen läses in och onload/tree_view är TRUE. Den virtuella rotkatalogen måste alltid ligga under den verkliga rotkatalogen.',
    'Sets whether to enable restoring of remote locations.': 'Anger om återställning av fjärrplatser ska aktiveras.',
    'If TRUE the file browser plugin will view the directory of the first opened document given that the file browser hasn’t been used yet. (Thus this generally applies to opening a document from the command line or opening it with Nautilus, etc.)': 'Om värdet är TRUE visas katalogen för det först öppnade dokumentet i filbläddraren, så länge den inte redan har använts. Det gäller vanligtvis dokument som öppnas från kommandoraden eller med Nautilus',
    'This value determines what files get filtered from the file browser. Valid values are: none (filter nothing), hide-hidden (filter hidden files) and hide-binary (filter binary files).': 'Det här värdet avgör vilka filer som filtreras bort i filbläddraren. Giltiga värden är: none (filtrera inget), hide-hidden (filtrera dolda filer) och hide-binary (filtrera binärfiler).',
    'The filter pattern to filter the file browser with. This filter works on top of the filter_mode.': 'Mönstret som används för att filtrera filbläddraren. Filtret tillämpas utöver inställningen filter_mode.',
    'Highlights every occurrences of selected text.': 'Färgmarkerar alla förekomster av den markerade texten.',
    'Forget you’re not using tabulations.': 'Du märker knappt att du använder blanksteg i stället för tabbar.',
    'Whether misspelled words are highlighted by default.': 'Om felstavade ord ska färgmarkeras som standard.',
    'The default language used for the spell-checking. Set to the empty string to take the best language available based on the environment.': 'Standardspråket för stavningskontrollen. Lämna strängen tom för att välja det lämpligaste tillgängliga språket utifrån systemmiljön.',
    'Whether to enable interactive completion.': 'Om interaktiv komplettering ska aktiveras.',
    'The minimum word size to complete.': 'Minsta ordlängd för komplettering.',
    'Document Words': 'Ord i dokumentet',
    'Minimum Word Size': 'Minsta ordlängd',
    'Open history menu': 'Öppna menyn Historik',
    'Comment out or uncomment a selected block of code.': 'Kommentera eller ta bort kommentaren från ett markerat kodblock.',
    'The top margin, in millimeters.': 'Den övre marginalen, i millimeter.',
    'Line Number Font for Printing': 'Typsnitt för radnummer vid utskrift',
    'Specifies the font to use for line numbers when printing. This will only take effect if the “Print Line Numbers” option is non-zero.': 'Anger vilket typsnitt som ska användas för radnummer vid utskrift. Gäller bara om alternativet ”Skriv ut radnummer” har ett värde större än noll.',
    'Number of minutes after which gedit will automatically save modified files. This will only take effect if the “Autosave” option is turned on.': 'Antal minuter mellan gångerna då gedit automatiskt sparar ändrade filer. Gäller bara om alternativet ”Spara automatiskt” är aktiverat.',
    'If you don’t save, changes from the last hour will be permanently lost.': 'Om du inte sparar går ändringarna från den senaste timmen förlorade permanent.',
    'Changes made to the document in the last hour will be permanently lost.': 'Ändringar som gjorts i dokumentet under den senaste timmen går förlorade.',
}

seen = set()
for e in p:
    if e.obsolete:
        continue
    if e.msgid in changes:
        if e.msgid_plural:
            raise RuntimeError(f'Unexpected plural mapping: {e.msgid}')
        e.msgstr = changes[e.msgid]
        if 'fuzzy' in e.flags:
            e.flags.remove('fuzzy')
        seen.add(e.msgid)

# Improve plural forms without changing the source placeholders or plural structure.
plural_changes = {
    'If you don’t save, changes from the last %ld second will be permanently lost.': {
        0: 'Om du inte sparar går ändringarna från den senaste %ld sekunden förlorade.',
        1: 'Om du inte sparar går ändringarna från de senaste %ld sekunderna förlorade.',
    },
    'If you don’t save, changes from the last minute and %ld second will be permanently lost.': {
        0: 'Om du inte sparar går ändringarna från den senaste minuten och ytterligare %ld sekund förlorade.',
        1: 'Om du inte sparar går ändringarna från den senaste minuten och ytterligare %ld sekunder förlorade.',
    },
    'If you don’t save, changes from the last %ld minute will be permanently lost.': {
        0: 'Om du inte sparar går ändringarna från den senaste %ld minuten förlorade.',
        1: 'Om du inte sparar går ändringarna från de senaste %ld minuterna förlorade.',
    },
    'If you don’t save, changes from the last hour and %d minute will be permanently lost.': {
        0: 'Om du inte sparar går ändringarna från den senaste timmen och ytterligare %d minut förlorade.',
        1: 'Om du inte sparar går ändringarna från den senaste timmen och ytterligare %d minuter förlorade.',
    },
    'If you don’t save, changes from the last %d hour will be permanently lost.': {
        0: 'Om du inte sparar går ändringarna från den senaste %d timmen förlorade.',
        1: 'Om du inte sparar går ändringarna från de senaste %d timmarna förlorade.',
    },
    'There is %d document with unsaved changes. Save changes before closing?': {
        0: 'Det finns %d dokument med osparade ändringar. Vill du spara ändringarna innan du stänger?',
        1: 'Det finns %d dokument med osparade ändringar. Vill du spara ändringarna innan du stänger?',
    },
    'Loading %d file…': {0: 'Läser in %d fil…', 1: 'Läser in %d filer…'},
    'Changes made to the document in the last %ld second will be permanently lost.': {
        0: 'Ändringar som gjorts i dokumentet under den senaste %ld sekunden går förlorade.',
        1: 'Ändringar som gjorts i dokumentet under de senaste %ld sekunderna går förlorade.',
    },
    'Changes made to the document in the last minute and %ld second will be permanently lost.': {
        0: 'Ändringar som gjorts i dokumentet under den senaste minuten och ytterligare %ld sekund går förlorade.',
        1: 'Ändringar som gjorts i dokumentet under den senaste minuten och ytterligare %ld sekunder går förlorade.',
    },
    'Changes made to the document in the last %ld minute will be permanently lost.': {
        0: 'Ändringar som gjorts i dokumentet under den senaste %ld minuten går förlorade.',
        1: 'Ändringar som gjorts i dokumentet under de senaste %ld minuterna går förlorade.',
    },
    'Changes made to the document in the last hour and %d minute will be permanently lost.': {
        0: 'Ändringar som gjorts i dokumentet under den senaste timmen och ytterligare %d minut går förlorade.',
        1: 'Ändringar som gjorts i dokumentet under den senaste timmen och ytterligare %d minuter går förlorade.',
    },
    'Changes made to the document in the last %d hour will be permanently lost.': {
        0: 'Ändringar som gjorts i dokumentet under den senaste %d timmen går förlorade.',
        1: 'Ändringar som gjorts i dokumentet under de senaste %d timmarna går förlorade.',
    },
}
for e in p:
    if not e.obsolete and e.msgid in plural_changes:
        e.msgstr_plural = plural_changes[e.msgid]
        seen.add(e.msgid)

missing = (set(changes) | set(plural_changes)) - seen
if missing:
    raise RuntimeError(f'Missing entries: {missing}')

# User supplied the preferred translator metadata for all changed GNOME files.
header = p.metadata
header['Last-Translator'] = 'Daniel Nylander <gnome@danielnylander.se>'
header['PO-Revision-Date'] = datetime.now(ZoneInfo('Europe/Stockholm')).strftime('%Y-%m-%d %H:%M%z')
p.metadata = header

out = f'{base}/gedit.main.sv.reviewed.po'
p.save(out)
print(f'Wrote {out}; mapped={len(changes)}; plural={len(plural_changes)}; changed ids={len(seen)}')
print('Unapplied:', sorted((set(changes) | set(plural_changes)) - seen))
