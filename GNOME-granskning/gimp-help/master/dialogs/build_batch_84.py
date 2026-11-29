from copy import deepcopy
from pathlib import Path
import polib

base=Path(__file__).parent
catalog=base/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po'
source_path=base/'upstream-current-2026-11-29.sv.po'
batch_path=base/'gimp-help-master-dialogs-2026-11-29-batch-84.po'
translations={
'Gradients that you create are automatically saved in the <filename>gradients</filename> folder of your personal <acronym>GIMP</acronym> directory. Any gradient files (ending with the extension <filename>.ggr</filename>) found in one of these folders, will automatically be loaded when you start <acronym>GIMP</acronym>. You can add more directories to the gradient search path, if you want to, in the Gradients tab of the <link linkend="gimp-prefs-folders-data">Data Folders</link> section of the Preferences dialog.':
'Gradienter som du skapar sparas automatiskt i mappen <filename>gradients</filename> i din personliga <acronym>GIMP</acronym>-katalog. Alla gradientfiler med filändelsen <filename>.ggr</filename> som finns i de här mapparna läses automatiskt in när du startar <acronym>GIMP</acronym>. Du kan lägga till fler kataloger i gradienternas sökväg under fliken Gradienter i avsnittet <link linkend="gimp-prefs-folders-data">Datamappar</link> i dialogrutan Inställningar.',
'This creates a copy of the currently selected gradient. You will be able to edit the copy as editing the original is not supported.':
'Skapar en kopia av den valda gradienten. Du kan redigera kopian, eftersom det inte går att redigera originalet.',
'This removes all traces of the gradient, if you have permission to do so. It asks for confirmation before doing anything.':
'Tar bort gradienten helt, om du har behörighet. Du får bekräfta innan något tas bort.',
'If you add gradients to your personal <filename>gradients</filename> folder by some means other than this dialog, this button causes the list to be reloaded, so that the new entries will be available.':
'Om du lägger till gradienter i din personliga mapp <filename>gradients</filename> på något annat sätt än via den här dialogrutan läser knappen in listan på nytt, så att de nya posterna blir tillgängliga.',
'The functions performed by these buttons can also be accessed from the dialog pop-up menu, activated by right-clicking anywhere in the gradient list, or via <guisubmenu>Gradient Menu</guisubmenu> in the Tab menu.':
'Du kan också komma åt funktionerna för de här knapparna via dialogrutans snabbmeny, som öppnas med ett högerklick var som helst i gradientlistan, eller via <guisubmenu>Gradientmeny</guisubmenu> i flikmenyn.',
'The gradient menu also gives you some additional functions:':
'Gradientmenyn innehåller även några ytterligare funktioner:',
'This allows you to save the gradient in the format used by the <application>POV-Ray</application> 3D ray-tracing program.':
'Med det här kommandot kan du spara gradienten i det format som används av <application>POV-Ray</application>, ett 3D-strålspårningsprogram.',
'Copy Gradient Location':'Kopiera gradientens plats',
'This command allows you to copy the gradient file location to the clipboard. You can then use it in a text editor.':
'Med det här kommandot kopierar du sökvägen till gradientfilen till urklippet. Sedan kan du använda den i en textredigerare.',
'<guilabel>Show in File Manager</guilabel> opens the location of the gradient in the default File Manager on your system.':
'<guilabel>Visa i filhanteraren</guilabel> öppnar platsen där gradienten finns i systemets standardfilhanterare.',
'This command creates a sample image filled with the selected gradient. You can select width and height of the image as well as the gradient direction in the dialog window.':
'Med det här kommandot skapar du en exempelbild fylld med den valda gradienten. I dialogrutan kan du ange bildens bredd och höjd samt gradientens riktning.',
'Save Gradient as CSS…':'Spara gradient som CSS…',
'Gradient CSS code snippet':'CSS-kodsnutt för gradient',
'The CSS (Cascading Style Sheets) language is used to format the display of HTML and XML files, for instance background color, background gradient, or font size. The "CSS Save" plug-in is a CSS3 linear gradient generator that allows you to save a CSS3 code snippet, containing the gradient data for a given GIMP gradient. This code snippet is a text file: you can copy-paste it to the stylesheet related to your HTML file, to get a gradient background on opening the HTML file in Firefox, Chrome or Safari web navigators. This CSS3 code snippet can also be used as a gradient in SVG files.':'CSS (Cascading Style Sheets) används för att formatera hur HTML- och XML-filer visas, till exempel bakgrundsfärg, bakgrundsgradient eller teckenstorlek. Insticksmodulen ”CSS Save” genererar linjära gradienter i CSS3 och kan spara en CSS3-kodsnutt med data för en viss GIMP-gradient. Kodsnutten är en textfil: kopiera den till formatmallen för din HTML-fil. Då visas en gradientbakgrund när du öppnar HTML-filen i webbläsaren Firefox, Chrome eller Safari. Kodsnutten kan även användas som gradient i SVG-filer.',
'Here is an example of a CSS3 code snippet, using the <guilabel>Blue Green</guilabel> gradient:':'Här är ett exempel på en CSS3-kodsnutt med gradienten <guilabel>Blue Green</guilabel>:',
}
full=polib.pofile(str(catalog),encoding='utf-8')
upstream=polib.pofile(str(source_path),encoding='utf-8')
entries={e.msgid:e for e in full if e.msgid and not e.obsolete}
source_entries={e.msgid:e for e in upstream if e.msgid and not e.obsolete}
if len(translations)!=15:raise SystemExit('Batch 84 must contain 15 reviewed rows')
subset=polib.POFile();subset.metadata=dict(upstream.metadata)
for source,target in translations.items():
 if source not in entries or source not in source_entries:raise SystemExit(f'Not present in current POT: {source[:90]!r}')
 entry=entries[source]
 if entry.fuzzy:raise SystemExit(f'Entry unexpectedly fuzzy: {source[:90]!r}')
 entry.msgstr=target
 subset.append(deepcopy(entry))
full.save(str(catalog));full.save(str(base/'gimp-help.master.dialogs.sv.working-2026-11-29.po'));subset.save(str(batch_path))
print(f'batch 84: {len(subset)} reviewed translations')
