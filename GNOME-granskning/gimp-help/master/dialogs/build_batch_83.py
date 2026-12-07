from copy import deepcopy
from pathlib import Path
import polib

base = Path(__file__).parent
catalog = base / 'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po'
source_path = base / 'upstream-current-2026-11-29.sv.po'
batch_path = base / 'gimp-help-master-dialogs-2026-11-29-batch-83.po'

translations = {
    'The <quote>Gradients</quote> dialog offers a gradient palette which is used to select a gradient &mdash; a set of colors arranged in a linear scale &mdash; for use with the <link linkend="gimp-tool-gradient">Gradient tool</link> and numerous other operations. It also gives you access to several functions for manipulating gradients. You can select a gradient by clicking on it in the list: it will then be shown in the Brush/Pattern/Gradient area of the Toolbox. A few dozen nice gradients come pre-installed with GIMP. You can create more using the <link linkend="gimp-gradient-editor-dialog">Gradient Editor</link>. General information about gradients and how they are used in GIMP can be found in the <link linkend="gimp-concepts-gradients">Gradients</link> section.':
        'Dialogrutan <quote>Gradienter</quote> innehåller en palett där du kan välja en gradient &mdash; en uppsättning färger ordnade längs en linjär skala &mdash; att använda med <link linkend="gimp-tool-gradient">gradientverktyget</link> och många andra funktioner. Här finns också flera funktioner för att hantera gradienter. Klicka på en gradient i listan: den aktuella gradienten visas då i verktygslådans område för pensel, mönster och gradient. GIMP levereras med några dussin fina gradienter. Du kan skapa fler med <link linkend="gimp-gradient-editor-dialog">gradientredigeraren</link>. Allmän information om gradienter och hur de används i GIMP finns i avsnittet <link linkend="gimp-concepts-gradients">Gradienter</link>.',
    'The first five gradients are particular: they reproduce the gradient between Foreground and background colors of toolbox in different ways.':
        'De fem första gradienterna är speciella: de återger på olika sätt övergången mellan verktygslådans förgrunds- och bakgrundsfärger.',
    '<guilabel>FG to BG (Hardedge)</guilabel>: only black and white with a sharp limit.':
        '<guilabel>FG to BG (Hardedge)</guilabel>: bara svart och vitt med en skarp gräns.',
    '<guilabel>FG to BG (HSV clock-wise/counter-clockwise Hue)</guilabel>: all hues in the color wheel between the Foreground and the background color, clockwise or counter-clockwise.':
        '<guilabel>FG to BG (HSV clock-wise/counter-clockwise Hue)</guilabel>: alla nyanser på färghjulet mellan förgrunds- och bakgrundsfärgen, medurs eller moturs.',
    '<guilabel>FG to BG (RGB)</guilabel>: default gradient, between the Foreground and the background colors of the Toolbox, in the RGB mode.':
        '<guilabel>FG to BG (RGB)</guilabel>: standardgradienten mellan verktygslådans förgrunds- och bakgrundsfärger i RGB-läge.',
    '<guilabel>FG to Transparent</guilabel>: only uses one color (the Foreground color) from complete opacity to complete transparency. This gradient is very useful when you work with softly blended collages or fog effects.':
        '<guilabel>FG to Transparent</guilabel>: använder bara en färg (förgrundsfärgen), från helt opak till helt genomskinlig. Den här gradienten är användbar när du arbetar med kollage med mjuka övergångar eller dimma.',
    'from the Toolbox, by clicking on the current gradient in the <link linkend="gimp-toolbox-indicator-area">Brush/Pattern/Gradient area</link> (if you have checked the <quote>Show active brush, pattern and gradient</quote> option in the <link linkend="gimp-prefs-toolbox">toolbox preferences</link>).':
        'från verktygslådan genom att klicka på den aktuella gradienten i området <link linkend="gimp-toolbox-indicator-area">för pensel, mönster och gradient</link> (om du har markerat alternativet <quote>Visa aktiv pensel, mönster och gradient</quote> under <link linkend="gimp-prefs-toolbox">inställningarna för verktygslådan</link>).',
    'From the image by using the <keycombo><keycap>Ctrl</keycap><keycap>G</keycap></keycombo> shortcut.':
        'Från bilden med kortkommandot <keycombo><keycap>Ctrl</keycap><keycap>G</keycap></keycombo>.',
    'In the <guimenu>Windows</guimenu> menu, there is a list of <link linkend="gimp-dockable-menu">detached windows</link> which exists only if at least one dialog remains open. In this case, you can raise the <quote>Gradients</quote> dialog from the main menu: <menuchoice><guimenu>Windows</guimenu><guimenuitem>Gradients</guimenuitem></menuchoice>.':
        'På menyn <guimenu>Fönster</guimenu> finns en lista över <link linkend="gimp-dockable-menu">frikopplade fönster</link>, men den visas bara om minst en dialogruta är öppen. Då kan du ta fram dialogrutan <quote>Gradienter</quote> från huvudmenyn: <menuchoice><guimenu>Fönster</guimenu><guimenuitem>Gradienter</guimenuitem></menuchoice>.',
    "The most basic, and most commonly used, operation with the dialog is simply to click on one of the gradients in the scrollable list, in order to make it GIMP's current gradient, which will then be used by any operation that involves a gradient.":
        'Det enklaste och vanligaste sättet att använda dialogrutan är att klicka på en gradient i den rullningsbara listan. Då blir den GIMPs aktuella gradient och används av alla funktioner som arbetar med gradienter.',
    'If you <emphasis>double-click</emphasis> on a gradient, you open the Gradient Editor where you will be able to edit its name. Note, however, that you are only allowed to change the names of gradients that you have created yourself, not the ones that come pre-installed with GIMP. If you try to rename a pre-installed gradient, you will be able to edit the name, but as soon as you hit return or click somewhere else, the name will revert to its original value. It is a general rule that you cannot alter the resources that GIMP pre-installs for you: brushes, patterns, gradients, etc; only ones that you create yourself.':
        'Om du <emphasis>dubbelklickar</emphasis> på en gradient öppnas gradientredigeraren, där du kan ändra dess namn. Du kan dock bara ändra namn på gradienter som du själv har skapat, inte på dem som följer med GIMP. Om du försöker byta namn på en medföljande gradient kan du redigera namnet, men det återställs när du trycker på Retur eller klickar någon annanstans. I allmänhet går det inte att ändra resurser som följer med GIMP: penslar, mönster och gradienter. Du kan bara ändra resurser som du själv har skapat.',
    'In the Tab menu, you can choose between <guimenuitem>View as Grid</guimenuitem> and <guimenuitem>View as List</guimenuitem>. In Grid mode, the gradients are laid out in a rectangular array. They look quite dazzling when viewed this way, but it is not very easy to pick the one you want, because of visual interference from the neighboring ones. In List mode, the more usable default, the gradients are lined up vertically, with each row showing its name.':
        'I flikmenyn kan du välja mellan <guimenuitem>Visa som rutnät</guimenuitem> och <guimenuitem>Visa som lista</guimenuitem>. I rutnätsläget visas gradienterna i ett rektangulärt rutnät. Det ser effektfullt ut, men det kan vara svårt att välja rätt gradient eftersom de intilliggande gradienterna stör synintrycket. I listläget, som är det mer användbara standardläget, visas gradienterna lodrätt med namnet på varje rad.',
    'In the Tab menu, the option <guilabel>Preview Size</guilabel> allows you to adapt the size of gradient previews to your liking.':
        'Med alternativet <guilabel>Förhandsvisningsstorlek</guilabel> i flikmenyn kan du anpassa storleken på gradienternas förhandsvisningar.',
    'This button activates the <link linkend="gimp-gradient-editor-dialog">Gradient Editor</link>.':
        'Knappen öppnar <link linkend="gimp-gradient-editor-dialog">gradientredigeraren</link>.',
    'This creates a new gradient, initialized as a simple grayscale, and activates the Gradient Editor so that you can alter it.':
        'Det här skapar en ny gradient som börjar som en enkel gråskala och öppnar gradientredigeraren så att du kan ändra den.',
}

full = polib.pofile(str(catalog), encoding='utf-8')
upstream = polib.pofile(str(source_path), encoding='utf-8')
entries = {e.msgid: e for e in full if e.msgid and not e.obsolete}
source_entries = {e.msgid: e for e in upstream if e.msgid and not e.obsolete}
if set(translations) != set(source_entries) & set(translations):
    raise SystemExit('Unexpected source mapping issue')
subset = polib.POFile()
subset.metadata = dict(upstream.metadata)
for source, target in translations.items():
    entry = entries[source]
    if entry.fuzzy:
        raise SystemExit(f'Entry became fuzzy unexpectedly: {source[:80]!r}')
    if source not in source_entries:
        raise SystemExit(f'Entry absent from latest POT: {source[:80]!r}')
    entry.msgstr = target
    subset.append(deepcopy(entry))
full.save(str(catalog))
# Keep the named in-progress working file in sync with the latest complete merge.
full.save(str(base / 'gimp-help.master.dialogs.sv.working-2026-11-29.po'))
subset.save(str(batch_path))
print(f'batch 83: {len(subset)} new translations; working catalog updated')
