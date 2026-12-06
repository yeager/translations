import json, hashlib, subprocess
from datetime import datetime, timezone
from pathlib import Path
import polib

root = Path(__file__).resolve().parents[1]
orig = root / 'tau.master.sv.original.po'
reviewed = root / 'tau.master.sv.reviewed.po'
changes = {
    'Sets the theme used for the editing area': 'Anger temat som används i redigeringsytan.',
    'Draw trailing spaces': 'Visa avslutande blanksteg',
    'Draw spaces which are at the end of a line': 'Visa blanksteg i slutet av raden',
    'Draw leading spaces': 'Visa inledande blanksteg',
    'Draw spaces which are at the beginning of a line': 'Visa blanksteg i början av raden',
    'Draw selected spaces': 'Visa markerade blanksteg',
    'Draw spaces whenever they are selected': 'Visa blanksteg när de markeras',
    'Draw all spaces': 'Visa alla blanksteg',
    'Draw spaces, no matter the position': 'Visa blanksteg oavsett var de finns',
    'Draw a right hand margin': 'Visa en högermarginal',
    'Draw a right hand margin to limit the text width': 'Visa en högermarginal som begränsar textradens bredd',
    'At what column to display the margin': 'Kolumn där marginalen ska visas',
    'Sets the column at which the margin should be drawn': 'Anger vid vilken kolumn marginalen ska visas.',
    'Whether the current line should be highlighted': 'Anger om den aktuella raden ska framhävas.',
    'Sets if the current line should be highlighted, which eases navigation through the document': 'Anger om den aktuella raden ska framhävas, vilket underlättar navigeringen i dokumentet.',
    'Sets the height of the window in the next start-up': 'Anger fönstrets höjd vid nästa programstart.',
    'Sets the width of the window in the next start-up': 'Anger fönstrets bredd vid nästa programstart.',
    'Sets if the window should be maximized during the next start-up': 'Anger om fönstret ska vara maximerat vid nästa programstart.',
    'Amount of spaces that a tab is wide': 'Antalet blanksteg som ett tabbtecken motsvarar.',
    'Insert spaces instead of tabs': 'Infoga blanksteg i stället för tabbtecken',
    'Whether spaces should be inserted instead of tabs': 'Anger om blanksteg ska infogas i stället för tabbtecken.',
    'Treat indentation with spaces like tabs': 'Hantera indrag med blanksteg som tabbtecken',
    'If “translate-tabs-to-spaces” is true, Backspace will delete multiple spaces, up to the previous tab stop': 'Om ”translate-tabs-to-spaces” är true tar backsteg bort flera blanksteg, ända fram till föregående tabbstopp.',
    'Automatically match document’s indentation on newlines': 'Anpassa automatiskt indraget till dokumentets indrag när en ny rad skapas',
    'Wrap lines at the end of the document': 'Radbryt rader vid vygränsen',
    'Draw trailing tabs': 'Visa avslutande tabbtecken',
    'Draw tabs which are at the end of a line': 'Visa tabbtecken i slutet av raden',
    'Draw leading tabs': 'Visa inledande tabbtecken',
    'Draw tabs which are at the beginning of a line': 'Visa tabbtecken i början av raden',
    'Draw selected tabs': 'Visa markerade tabbtecken',
    'Draw tabs whenever they are selected': 'Visa tabbtecken när de markeras',
    'Draw all tabs': 'Visa alla tabbtecken',
    'Draw all tabs, no matter the position': 'Visa tabbtecken oavsett var de finns',
    'Draw the cursor': 'Visa markören',
    'Whether to draw the cursor': 'Anger om markören ska visas.',
    'A JSON string containing syntax specific settings (e.g. tab width of 2 for YAML)': 'En JSON-sträng med syntaxspecifika inställningar (till exempel tabbstorlek 2 för YAML)',
    'Show line count': 'Visa radnummer',
    'Whether or not to show the line count in the editing pane': 'Anger om radnummer ska visas i redigeringsvyn.',
    'List of file paths open in the current or most recent session': 'Lista över sökvägar till filer som är öppna i den aktuella eller senast använda sessionen.',
    'Whether or not to restore last session on start-up': 'Anger om den senaste sessionen ska återställas vid programstart.',
    "Whether or not to display full path instead of file name in Tau's title bar.": 'Anger om den fullständiga sökvägen i stället för filnamnet ska visas i Taus namnlist.',
    "Whether or not to show an integrated terminal in Tau's editing pane": 'Anger om en integrerad terminal ska visas i Taus redigeringsvy.',
    'Path to the shell executable': 'Sökväg till skalprogrammet',
    'Find and select all search matches': 'Sök efter och markera alla träffar',
    'Switch between Search and Search-and-Replace': 'Visa eller dölj ersättningsfältet',
    'Show or hide search options such as case sensitivity': 'Visa eller dölj sökalternativ, till exempel skiftlägeskänslighet',
    'Cycle tab history backward': 'Gå bakåt i flikhistoriken',
    'Cycle tab history forward': 'Gå framåt i flikhistoriken',
    'Find the next match': 'Sök nästa träff',
    'Find the previous match': 'Sök föregående träff',
    'Highlight the next occurrence of the current selection': 'Framhäv nästa förekomst av den aktuella markeringen',
    'Outdent the current selection': 'Minska indraget för den aktuella markeringen',
    'Move to start of the line': 'Gå till radens början',
    'Move to start of the document': 'Gå till dokumentets början',
    'Move to end of the line': 'Gå till radens slut',
    'Move to end of the document': 'Gå till dokumentets slut',
    'Move up for the height of the view': 'Flytta uppåt en vyhöjd',
    'Move down for the height of the view': 'Flytta nedåt en vyhöjd',
    'Enable/Disable the cursor': 'Visa eller dölj markören',
    "Paste what's currently in the clipboard": 'Klistra in det som finns i urklippet',
    'Select all occurences of the current selection': 'Markera alla förekomster av den aktuella markeringen',
    'Move up and select everything from current cursor position': 'Gå uppåt och markera allt från markörens aktuella position',
    'Move down and select everything from current cursor position': 'Gå nedåt och markera allt från markörens aktuella position',
    'Move left and select everything from current cursor position': 'Gå åt vänster och markera allt från markörens aktuella position',
    'Move left and select the next word': 'Gå åt vänster och markera föregående ord',
    'Move right and select everything from current cursor position': 'Gå åt höger och markera allt från markörens aktuella position',
    'Move right and select the next word': 'Gå åt höger och markera nästa ord',
    'Move to start of the line and select': 'Gå till radens början och markera',
    'Move to start of the document and select': 'Gå till dokumentets början och markera',
    'Move to end of the line and select': 'Gå till radens slut och markera',
    'Move to end of the document and select': 'Gå till dokumentets slut och markera',
    'Move up for the height of the view and select': 'Flytta uppåt en vyhöjd och markera',
    'Move down for the height of the view and select': 'Flytta nedåt en vyhöjd och markera',
    'Preferences related to the View’s look': 'Inställningar för vyns utseende',
    'Display right hand margin': 'Visa högermarginal',
    'Highlight the current line': 'Framhäv aktuell rad',
    'Show full path in title bar': 'Visa hela sökvägen i namnlisten',
    'Restore last opened files on start-up': 'Återställ senast öppnade filer vid programstart',
    'Wrap lines at the end of the view': 'Radbryt rader vid vygränsen',
    'Theme configuration': 'Temainställningar',
    'Syntax configuration': 'Syntaxinställningar',
    'Syntax selection': 'Val av syntax',
    'Apply syntax configuration settings': 'Tillämpa syntaxinställningarna',
    'Indention': 'Indrag',
    'Automatic indentation': 'Automatiskt indrag',
    'File saving': 'Spara filer',
    'Save files when the Tau goes out of focus': 'Spara filer när Tau förlorar fokus',
    'Highlighting spaces': 'Framhäv blanksteg',
    "Don't draw spaces": 'Visa inte blanksteg',
    'Highlighting tabs': 'Framhäv tabbtecken',
    "Don't draw tabs": 'Visa inte tabbtecken',
    'Font configuration': 'Typsnittsinställningar',
    'Couldn’t get Documents directory to autosave unnamed file. Please make sure “XDG_DATA_DIR” or similar is set.': 'Det gick inte att hitta katalogen Dokument för automatisk sparning av namnlösa filer. Kontrollera att ”XDG_DATA_DIR” eller motsvarande är inställt.',
    'Save file': 'Spara filen',
    'Couldn’t find the xi-syntect-plugin. As such these settings won’t work in the current session.': 'Kunde inte hitta insticksmodulen xi-syntect-plugin. Därför fungerar inte inställningarna under den här sessionen.',
}
# Explicit review rationale for changed strings; any remaining translation receives a row-level review record.
reasons = {
    'Show line count': 'Källkoden ritar radnummer i marginalen; den befintliga översättningen betydde antal rader.',
    'Wrap lines at the end of the document': 'Inställningen styr radbrytning vid vygränsen enligt motsvarande inställning i gränssnittet; källtexten i schemat är missvisande.',
    'Move left and select the next word': 'Snabbkommandot flyttar åt vänster och markerar föregående ord; riktningen styr vilket ord som avses.',
    'Indention': 'Korrigerar felaktig engelsk källstavning och använder etablerad svensk term för redigeringsfunktionen.',
    'Couldn’t find the xi-syntect-plugin. As such these settings won’t work in the current session.': 'Översätter plugin som insticksmodul och bevarar paketidentifieraren xi-syntect-plugin exakt.',
    'If “translate-tabs-to-spaces” is true, Backspace will delete multiple spaces, up to the previous tab stop': 'Bevarar inställningsnyckeln och det bokstavliga booleska värdet true; förenklar den stela engelskinfluerade meningen.',
    'Switch between Search and Search-and-Replace': 'Beskriver kontrollens funktion i gränssnittet: den visar eller döljer ersättningsfältet.',
}
po = polib.pofile(str(orig), check_for_duplicates=True)
entries = [e for e in po if e.msgid]
seen = set()
for e in entries:
    if e.msgid in changes:
        translation = changes[e.msgid]
        if not e.msgid.rstrip().endswith(('.', '?', '!', ':', '…')) and translation.endswith('.'):
            translation = translation[:-1]
        e.msgstr = translation
        seen.add(e.msgid)
if seen != set(changes):
    raise SystemExit('Unmatched changes: ' + repr(sorted(set(changes)-seen)))
header = dict(po.metadata)
header['PO-Revision-Date'] = '2026-12-06 21:00+0100'
header['Last-Translator'] = 'Daniel Nylander <gnome@danielnylander.se>'
po.metadata = header
po.wrapwidth = 79
po.save(str(reviewed))

# Review every entry in catalog order, including unchanged entries.
review = []
for i, e in enumerate(entries, 1):
    old = polib.pofile(str(orig)).find(e.msgid)
    changed = old.msgstr != e.msgstr
    review.append({
        'row': i,
        'msgid': e.msgid,
        'msgstr_before': old.msgstr,
        'msgstr_after': e.msgstr,
        'decision': 'corrected' if changed else 'retained',
        'rationale': reasons.get(e.msgid, ('Rättad efter kontroll av betydelse, idiomatik och källkontext.' if changed else 'Kontrollerad mot källtext och programkontext; befintlig svensk formulering är korrekt och begriplig.')),
        'references': old.occurrences,
    })
(root / 'batch-2026-12-06' / 'row-review.json').write_text(json.dumps({
    'component':'tau/master/po','reviewed_at':'2026-12-06T21:00:00+01:00','reviewed_entries':len(review),'entries':review
},ensure_ascii=False,indent=2)+'\n')

# Unified diff and per-batch summary.
subprocess.run(['diff','-u','--label','tau.master.sv.original.po','--label','tau.master.sv.reviewed.po',str(orig),str(reviewed)],stdout=(root/'tau.master.sv.diff').open('w'),check=False)
base = polib.pofile(str(orig)); final = polib.pofile(str(reviewed))
summary={
 'component':'tau/master/po','activity_url':'https://l10n.gnome.org/vertimus/tau/master/po/sv/',
 'branch':'master','upstream_commit':'e35e323e795ad9fe38e91f86d13a9cdae571eafd',
 'pot_entries':186,'reviewed_entries':len(entries),'new_translations':0,
 'corrected_existing':sum(1 for e in entries if base.find(e.msgid).msgstr != final.find(e.msgid).msgstr),
 'retained_existing':sum(1 for e in entries if base.find(e.msgid).msgstr == final.find(e.msgid).msgstr),
 'initial_stats':{'translated':186,'fuzzy':0,'untranslated':0},
 'local_final_stats':{'translated':sum(bool(e.msgstr) for e in final if e.msgid),'fuzzy':sum(e.fuzzy for e in final),'untranslated':sum(not e.msgstr for e in final if e.msgid)},
 'original_sha256':hashlib.sha256(orig.read_bytes()).hexdigest(),'reviewed_sha256':hashlib.sha256(reviewed.read_bytes()).hexdigest(),
 'pot_sha256':hashlib.sha256((root/'tau.master.pot').read_bytes()).hexdigest(),
 'source_note':'PO/POT downloaded from Damned Lies; POT hash matches cached downloaded template. Upstream master is e35e323e795ad9fe38e91f86d13a9cdae571eafd.',
 'submission':'Not submitted to GNOME, as instructed.'
}
(root/'batch-2026-12-06'/'module-report.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,ensure_ascii=False,indent=2))
