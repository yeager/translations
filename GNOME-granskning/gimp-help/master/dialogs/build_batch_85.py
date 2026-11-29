from copy import deepcopy
from pathlib import Path
import polib

base=Path(__file__).parent
catalog=base/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po'
upstream_path=base/'upstream-before-batch-85-2026-11-29.sv.po'
pot_path=base/'source/gimp-help.master.dialogs.2026-11-29-before-batch-85.pot'
batch_path=base/'gimp-help-master-dialogs-2026-11-29-batch-85.po'
translations={
'A CSS snippet created with Save as CSS':'CSS-kodsnutt som skapats med Spara som CSS',
'\nbackground-image: linear-gradient(top, rgb(0,123,255) 0%, rgb(72,226,255) 56%,\n     rgb(0,255,161) 100%);\n              ':'\nbackground-image: linear-gradient(top, rgb(0,123,255) 0%, rgb(72,226,255) 56%,\n     rgb(0,255,161) 100%);\n              ',
'You can use tags to reorganize the gradients display. See <xref linkend="gimp-tagging"/>.':'Du kan använda taggar för att organisera visningen av gradienter. Se <xref linkend="gimp-tagging"/>.',
'The <quote>Fonts</quote> dialog is used for selecting fonts for the <link linkend="gimp-tool-text">Text tool</link>. It also allows you to refresh the list of available fonts, if you add new ones to your system while GIMP is running.':'Dialogrutan <quote>Typsnitt</quote> används för att välja typsnitt till <link linkend="gimp-tool-text">Textverktyget</link>. Du kan också uppdatera listan över tillgängliga typsnitt om du lägger till nya i systemet medan GIMP körs.',
'from the Tool Options for the Text tool. If you click on the <quote>Font</quote> button, a Font-selector pops up. In the lower right corner is a button that, if pressed, brings up the <quote>Fonts</quote> dialog.':'från verktygsalternativen för Textverktyget. Om du klickar på knappen <quote>Typsnitt</quote> öppnas en typsnittsväljare. Längst ned till höger finns en knapp som öppnar dialogrutan <quote>Typsnitt</quote> när du trycker på den.',
'In the <guimenu>Windows</guimenu> menu, there is a list of <link linkend="gimp-dockable-menu">detached windows</link> which exists only if at least one dialog remains open. In this case, you can raise the <quote>Fonts</quote> dialog from the main menu: <menuchoice><guimenu>Windows</guimenu><guimenuitem>Fonts</guimenuitem></menuchoice>.':'I menyn <guimenu>Fönster</guimenu> finns en lista över <link linkend="gimp-dockable-menu">fristående fönster</link>, men bara om minst en dialogruta fortfarande är öppen. Då kan du ta fram dialogrutan <quote>Typsnitt</quote> via huvudmenyn: <menuchoice><guimenu>Fönster</guimenu><guimenuitem>Typsnitt</guimenuitem></menuchoice>.',
'Using the Fonts dialog':'Använda dialogrutan Typsnitt',
'The most basic thing you can do is to select a font by clicking on it: this font will then be used by the Text tool. If instead of clicking and releasing, you hold down the left mouse button with the pointer positioned over the font example (<quote>Aa</quote>), a window showing a larger text example will pop up (<quote>Pack my box with five dozen liquor jugs</quote>).':'Det enklaste är att klicka på ett typsnitt för att välja det: sedan används det av Textverktyget. Om du i stället håller ned vänster musknapp med pekaren över typsnittsexemplet (<quote>Aa</quote>), visas ett fönster med ett större textprov (<quote>Den snabba räven hoppar över den lata hunden</quote>).',
'Dialog in Grid View':'Dialogruta i rutnätsvy',
'Dialog in List View':'Dialogruta i listvy',
'In the Tab menu for the Fonts dialog, you can choose between <guimenuitem>View as Grid</guimenuitem> and <guimenuitem>View as List</guimenuitem>. In Grid mode, the fonts are laid out in a rectangular array. In List mode, they are lined up vertically, with each row showing an example of the appearance of the font (<quote>Aa</quote>), followed by the name of the font.':'I flikmenyn för dialogrutan Typsnitt kan du välja mellan <guimenuitem>Visa som rutnät</guimenuitem> och <guimenuitem>Visa som lista</guimenuitem>. I rutnätsläget visas typsnitten i ett rektangulärt rutnät. I listläget visas de lodrätt, med ett exempel på typsnittets utseende (<quote>Aa</quote>) följt av typsnittets namn på varje rad.',
'Refresh font list':'Uppdatera typsnittslistan',
'Pressing this button at the bottom of the dialog causes the system font list to be rescanned. This may be useful if you add new fonts while GIMP is running, and want to make them accessible for the Text tool. You can also cause the font list to be rescanned by right-clicking in the font display, and selecting <quote>Rescan Font List</quote> from the menu that pops up (it is actually the only option in the menu).':'Om du trycker på den här knappen längst ned i dialogrutan genomsöks systemets typsnittslista på nytt. Det kan vara användbart om du lägger till nya typsnitt medan GIMP körs och vill göra dem tillgängliga för Textverktyget. Du kan också genomsöka listan igen genom att högerklicka i typsnittsvisningen och välja <quote>Sök igenom typsnittslistan på nytt</quote> i snabbmenyn (det är faktiskt det enda alternativet där).',
'You can change the size of the font previews in the dialog using the <quote>Preview Size</quote> submenu of the dialog\'s Tab menu.':'Du kan ändra storleken på typsnittsförhandsvisningarna i dialogrutan med undermenyn <quote>Förhandsvisningsstorlek</quote> i dialogrutans flikmeny.',
'xwd':'xwd',
'You can export your image in xwd format, which is short for <quote>X window dump</quote> format, when you choose the <quote>.xwd</quote> extension, or explicitly choose <quote>X window dump</quote> as file type in the export dialog.':'Du kan exportera bilden i formatet xwd, en förkortning av <quote>X Window Dump</quote>, genom att välja filändelsen <quote>.xwd</quote> eller uttryckligen välja <quote>X Window Dump</quote> som filtyp i exportdialogrutan.',
'There are no settings to choose from. No export dialog will open after you have chosen your filename. It will automatically start the export.':'Det finns inga inställningar att välja. Ingen exportdialogruta öppnas när du har valt filnamn. Exporten startar automatiskt.',
'xpm':'xpm',
'You can export your image in XPM format, which is short for <quote>X PixMap</quote> format, when you choose the <quote>.xpm</quote> extension, or explicitly choose <quote>X PixMap image</quote> as file type in the export dialog.':'Du kan exportera bilden i XPM-format, en förkortning av formatet <quote>X PixMap</quote>, genom att välja filändelsen <quote>.xpm</quote> eller uttryckligen välja <quote>X PixMap-bild</quote> som filtyp i exportdialogrutan.',
'This format is a successor for the older <link linkend="file-xbm-export">X BitMap</link> format and supports color images. <acronym>GIMP</acronym> does not support setting an icon hot spot for this format.':'Det här formatet efterträder det äldre <link linkend="file-xbm-export">X BitMap</link>-formatet och stöder färgbilder. <acronym>GIMP</acronym> stöder inte att ange ikonens hotspot i det här formatet.',
'xmc':'xmc',
'This formats creates X11 mouse cursor files that can be used as mouse cursors on the X11 platform.':'Det här formatet skapar X11-filer för muspekare som kan användas som muspekare på X11-plattformen.',
}
full=polib.pofile(str(catalog),encoding='utf-8')
upstream=polib.pofile(str(upstream_path),encoding='utf-8')
pot=polib.pofile(str(pot_path),encoding='utf-8')
entries={e.msgid:e for e in full if e.msgid and not e.obsolete}
sources={e.msgid:e for e in upstream if e.msgid and not e.obsolete}
potids={e.msgid for e in pot if e.msgid and not e.obsolete}
if len(translations)!=22: raise SystemExit(f'Expected 22 entries, found {len(translations)}')
subset=polib.POFile();subset.metadata=dict(upstream.metadata)
for src,target in translations.items():
 if src not in entries or src not in sources or src not in potids: raise SystemExit(f'Not present in current POT/upstream: {src[:120]!r}')
 entry=entries[src]
 if entry.msgstr: raise SystemExit(f'Entry was already filled: {src[:100]!r}')
 if entry.fuzzy: raise SystemExit(f'Entry unexpectedly fuzzy: {src[:100]!r}')
 if target==src: entry.msgstr=src
 else: entry.msgstr=target
 subset.append(deepcopy(entry))
full.save(str(catalog));full.save(str(base/'gimp-help.master.dialogs.sv.working-2026-11-29.po'));subset.save(str(batch_path))
print(f'Batch 85: {len(subset)} entries; catalog updated')
