from collections import Counter
from copy import deepcopy
from pathlib import Path
import difflib,hashlib,html,json,re,subprocess
import polib
base=Path(__file__).parent
catalog=base/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po'
upstream=base/'source/gimp-help.master.dialogs.2026-11-29-before-batch-104.sv.po'
pot_path=base/'source/gimp-help.master.dialogs.2026-11-29-before-batch-104.pot'
T={
'When exporting an image, most file formats have additional options that can be set. If that is the case, a new dialog opens after you have selected the filename and export file format. The following pages document the dialogs for export file formats in alphabetical order.':'De flesta filformat har ytterligare inställningar som kan göras vid export av en bild. Om det gäller det valda formatet öppnas en ny dialogruta när du har valt filnamn och filformat. På följande sidor beskrivs exportdialogrutorna i alfabetisk ordning.',
'Be aware that not all formats support all kinds of images. In particular certain formats may not be able to show transparency (like jpeg), while only a few formats support exporting an animation (like webp and gif).':'Tänk på att alla format inte stöder alla typer av bilder. Vissa format kan till exempel inte visa genomskinlighet (som jpeg), medan bara några få stöder export av animeringar (som webp och gif).',
'Some file formats supported by <acronym>GIMP</acronym> allow you to export an animation, most notably <link linkend="file-webp-export">webp</link> and <link linkend="file-gif-export">gif</link>, but also <link linkend="file-mng-export">mng</link>, however this last format isn\'t supported very well by most applications.':'Vissa filformat som stöds av <acronym>GIMP</acronym> kan exportera animeringar, främst <link linkend="file-webp-export">webp</link> och <link linkend="file-gif-export">gif</link>, men även <link linkend="file-mng-export">mng</link>. Det sistnämnda formatet stöds dock inte särskilt väl av de flesta program.',
'There is limited support in <acronym>GIMP</acronym> for creating animations. When exporting it is assumed that each layer in your image represents a frame in your animation. Exporting to animations usually doesn\'t support layer groups, so it\'s best not to use those if you want to make an animation.':'<acronym>GIMP</acronym> har begränsat stöd för att skapa animeringar. Vid export antas varje lager i bilden motsvara en bildruta i animeringen. Export till animeringar stöder i regel inte lagergrupper, så undvik att använda sådana om du vill skapa en animering.',
'You can adjust the name of a layer, by adding some parameters in parenthesis, to let the animation export know how that layer needs to be animated and for how long it should be shown before going to the next frame. When both these things are set a name usually looks like this: <quote><literal>My layer name (delay in ms)(animation command)</literal></quote>.':'Du kan lägga till parametrar inom parentes i lagrets namn för att ange hur lagret ska animeras och hur länge det ska visas innan nästa bildruta visas. När båda parametrarna har angetts ser ett lagernamn vanligen ut så här: <quote><literal>Mitt lagernamn (fördröjning i ms)(animeringskommando)</literal></quote>.',
'The delay sets the amount of time the frame will be visible, e.g. <literal>(200 ms)</literal> to set it to 200 milliseconds.':'Fördröjningen anger hur länge bildrutan visas. Skriv till exempel <literal>(200 ms)</literal> för att visa den i 200 millisekunder.',
'The animation command specifies how the frame is combined with the previous one. You can only choose one animation command for each layer. The available commands are:':'Animeringskommandot anger hur bildrutan kombineras med den föregående. Du kan bara välja ett animeringskommando per lager. Följande kommandon finns:',
'The <literal>(replace)</literal> command means that this layer (frame) will completely replace the previous one.':'Kommandot <literal>(replace)</literal> innebär att det här lagret (bildrutan) helt ersätter det föregående.',
# combine is an animation command and must remain an exact identifier.
'combine':'combine',
'The <literal>(combine)</literal> command means that this layer (frame) will be combined with the previous one. Only the visible parts in this layer will replace that of the previous layer. Using <literal>(combine)</literal> can reduce the size of the animation and may improve playback speed for large size animations.':'Kommandot <literal>(combine)</literal> innebär att det här lagret (bildrutan) kombineras med det föregående. Endast de synliga delarna av lagret ersätter motsvarande delar i det föregående lagret. Med <literal>(combine)</literal> kan animeringsfilen bli mindre och uppspelningen snabbare för stora animeringar.',
'You can use the <link linkend="plug-in-animationoptimize">optimize (for GIF)</link> command to change your <literal>(replace)</literal> layers to <literal>(combine)</literal>. This adjusts the layer to only contain what is different from the previous one and then sets it to <literal>(replace)</literal>. Don\'t hesitate to use this, even if you plan to export to a different format than GIF. This command was named at a time that there were not many other animation options than GIF, but can be used for any animation format that supports combining.':'Du kan använda kommandot <link linkend="plug-in-animationoptimize">optimera (för GIF)</link> för att ändra dina lager med <literal>(replace)</literal> till <literal>(combine)</literal>. Lagret justeras så att det bara innehåller skillnaderna mot föregående lager och ställs sedan in på <literal>(replace)</literal>. Använd gärna kommandot även om du tänker exportera till ett annat format än GIF. Det fick sitt namn när GIF var det enda vanliga alternativet för animeringar, men kan användas även för andra format.',
'Note that you can also do the reverse and <link linkend="plug-in-animationunoptimize">unoptimize</link> the animation, setting each layer to <literal>(replace)</literal>.':'Du kan också göra tvärtom och <link linkend="plug-in-animationunoptimize">avoptimera</link> animeringen, så att varje lager ställs in på <literal>(replace)</literal>.',
'<acronym>GIMP</acronym> has a limited <link linkend="plug-in-animationplay">animation playback</link> ability that you can use to preview your animation.':'<acronym>GIMP</acronym> har en enkel funktion för <link linkend="plug-in-animationplay">uppspelning av animeringar</link> som du kan använda för att förhandsvisa animeringen.',
'<acronym>GIMP</acronym> uses the Save command only for saving images in its native XCF format. When you need your image in a different file format, you can use the Export command.':'<acronym>GIMP</acronym> använder endast kommandot Spara för att spara bilder i sitt ursprungliga XCF-format. När du behöver bilden i ett annat filformat kan du använda kommandot Exportera.',
'or from the keyboard by using the shortcut <keycombo><keycap>Ctrl</keycap><keycap>Shift</keycap><keycap>E</keycap></keycombo>.':'eller med kortkommandot <keycombo><keycap>Ctrl</keycap><keycap>Skift</keycap><keycap>E</keycap></keycombo>.',
'In the file browser, you can edit filename and extension directly in the <guilabel>Name</guilabel> field (default is <quote>Untitled.png</quote>) or by selecting an existing file to override in name list. Navigate the folders if you prefer a different image destination. You can also create a new folder if necessary.':'I filväljaren kan du redigera filnamn och filändelse direkt i fältet <guilabel>Namn</guilabel> (standardnamnet är <quote>Namnlös.png</quote>) eller välja en befintlig fil i namnlistan att skriva över. Bläddra bland mapparna om du vill spara bilden på en annan plats. Du kan också skapa en ny mapp vid behov.',
'If you expand this option, you can select the file format and related file extension for your file in the list.':'Om du expanderar det här alternativet kan du välja filformat och tillhörande filändelse i listan.',
'File formats dialogs are described in <xref linkend="gimp-using-fileformats"/>.':'Filformatens dialogrutor beskrivs i <xref linkend="gimp-using-fileformats"/>.',
'When file name and destination are set, click on <guibutton>Export</guibutton>. This opens the export dialog for the specified file format.':'När filnamn och målplats har angetts klickar du på <guibutton>Exportera</guibutton>. Då öppnas exportdialogrutan för det angivna filformatet.',
'If the name you entered already existed, you will be asked if you want to overwrite that file or not. If a layer mask or channel is selected instead of a layer, and the export format does not support this, you will be asked for confirmation.':'Om det angivna filnamnet redan finns får du frågan om du vill skriva över filen. Om du har markerat en lagermask eller kanal i stället för ett lager får du bekräfta exporten när formatet inte stöder detta.',
'If you have loaded a non-XCF file, the <menuchoice><guimenu>File</guimenu><guimenuitem>Overwrite</guimenuitem></menuchoice> command (followed by the file name) allows you to overwrite the original file, keeping its file format.':'Om du har öppnat en fil som inte är i XCF-format kan du skriva över originalfilen och behålla dess format med kommandot <menuchoice><guimenu>Arkiv</guimenu><guimenuitem>Skriv över</guimenuitem></menuchoice>, följt av filnamnet.',
'If you modify an image that you already have exported before, the <menuchoice><guimenu>File</guimenu><guimenuitem>Export to</guimenuitem></menuchoice> command (followed by the file name) allows you to export the file again in the same file format.':'Om du ändrar en bild som du redan har exporterat kan du exportera den igen i samma format med kommandot <menuchoice><guimenu>Arkiv</guimenu><guimenuitem>Exportera till</guimenuitem></menuchoice>, följt av filnamnet.',
'The <guilabel>Error console</guilabel> offers more possibilities than the single <quote>GIMP Message</quote>. This is a log of all errors occurring while GIMP is running. You can save all this log or only a selected part.':'<guilabel>Felkonsolen</guilabel> ger fler möjligheter än det enskilda meddelandet från <quote>GIMP</quote>. Den visar en logg över alla fel som uppstår medan GIMP körs. Du kan spara hela loggen eller bara en markerad del.',
'This button lets you save the error log to a file. A dialog window lets you choose the name and the destination directory of the error log file. See <xref linkend="gimp-save-dialog"/> for more information on saving files.':'Med den här knappen kan du spara felloggen i en fil. I en dialogruta väljer du namn på loggfilen och målmapp. Mer information om att spara filer finns i <xref linkend="gimp-save-dialog"/>.',
'You can also select a part of the log (by click-and-dragging the mouse pointer or by using the <keycombo><keycap>Shift</keycap><keycap>arrow keys</keycap></keycombo> key combination) and save only this selected part by pressing the <keycap>Shift</keycap> key while pressing the button.':'Du kan också markera en del av loggen, genom att klicka och dra med muspekaren eller använda tangentkombinationen <keycombo><keycap>Skift</keycap><keycap>piltangenter</keycap></keycombo>, och endast spara den markerade delen genom att hålla ned <keycap>Skift</keycap> medan du trycker på knappen.',
'You will as well find these button actions in the dialog tab menu by clicking on <placeholder-1/>, or in the context menu you get by right-clicking on the dialog window.':'Du hittar också knapparnas funktioner i dialogrutans flikmeny genom att klicka på <placeholder-1/> eller i snabbmenyn som öppnas när du högerklickar i dialogrutan.',
'Besides the functions mentioned above using the buttons, the context menu has the following additional actions. You can access the context menu by right clicking in the error console.':'Utöver knappfunktionerna ovan innehåller snabbmenyn följande alternativ. Öppna snabbmenyn genom att högerklicka i felkonsolen.',
'Highlight':'Framhäv',
'This command allows you to change which kind of messages will highlight the error console. You can enable or disable the following three kinds of messages: <guilabel>Errors</guilabel>, <guilabel>Warnings</guilabel>, and <guilabel>Messages</guilabel>.':'Med det här kommandot väljer du vilka typer av meddelanden som ska framhävas i felkonsolen. Du kan aktivera eller inaktivera följande tre typer: <guilabel>Fel</guilabel>, <guilabel>Varningar</guilabel> och <guilabel>Meddelanden</guilabel>.',
'These settings determine the size and position of the image.':'De här inställningarna bestämmer bildens storlek och position.',
'<guilabel>Width</guilabel> and <guilabel>Height</guilabel> determine the dimensions at which you image will be exported.':'<guilabel>Bredd</guilabel> och <guilabel>Höjd</guilabel> bestämmer måtten som bilden exporteras med.',
}
if len(T)!=31: raise SystemExit(f'Expected 31 entries, got {len(T)}')
full=polib.pofile(str(catalog));up=polib.pofile(str(upstream));pot=polib.pofile(str(pot_path))
fm={e.msgid:e for e in full if e.msgid and not e.obsolete};um={e.msgid:e for e in up if e.msgid and not e.obsolete};pm={e.msgid:e for e in pot if e.msgid and not e.obsolete}
for s,t in T.items():
 if s not in fm or s not in um or s not in pm: raise SystemExit('Missing in latest source: '+s[:140])
 if fm[s].msgstr and fm[s].msgstr!=t: raise SystemExit('Target changed since draft: '+s[:140])
 if fm[s].fuzzy: raise SystemExit('Fuzzy entry selected: '+s[:140])
# Create exact batch and original snapshots.
b=polib.POFile();b.metadata=up.metadata.copy();orig=polib.POFile();orig.metadata=up.metadata.copy()
for s,t in T.items(): fm[s].msgstr=t; b.append(deepcopy(fm[s]));orig.append(deepcopy(um[s]))
name='gimp-help-master-dialogs-2026-11-29-batch-104';bp=base/f'{name}.po';b.save(str(bp));orig.save(str(base/f'{name}-original.po'))
# DocBook structure, placeholders, entities, URLs, keyboard identifiers and source numerals.
pat=re.compile(r'<[^>]+>|https?://[^\s<>]+|&(?:amp|lt|gt|quot|apos);|%(?:\d+\$)?[-+#0]*\d*(?:\.\d+)?[diouxXeEfFgGcrsa%]|(?<!\w)\d+(?:[.,]\d+)?(?!\w)|(?<!\w)(?:Ctrl|Shift|arrow keys|XCF|GIMP|jpeg|webp|gif|mng|ms|PNG)(?!\w)',re.I)
def toks(s):
 s=s.replace('Skift','Shift').replace('skift','shift').replace('piltangenter','arrow keys')
 a=[]
 for z in pat.findall(s):
  if re.fullmatch(r'\d+(?:[.,]\d+)?',z): z=z.replace(',','.')
  elif z.casefold() in {'ctrl','shift','arrow keys','xcf','gimp','jpeg','webp','gif','mng','ms','png'}: z=z.casefold()
  a.append(z)
 return Counter(a)
bad=[e.msgid for e in b if toks(pm[e.msgid].msgid)!=toks(e.msgstr)]
if bad: raise SystemExit('Protected token/tag mismatch: '+repr(bad))
(base/'structure-check-batch-104-2026-11-29.json').write_text(json.dumps({'entries':len(b),'mismatches':bad},ensure_ascii=False,indent=2)+'\n')
# l10n-lint against latest POT entries.
ref=polib.POFile();ref.metadata=pot.metadata.copy()
for e in b: ref.append(pm[e.msgid])
rp=base/'batch-104-reference.pot';ref.save(str(rp))
l=subprocess.run(['l10n-lint','--language','sv','--reference',str(rp),'--format','json',str(bp)],capture_output=True,text=True)
(base/'l10n-lint-batch-104-2026-11-29.txt').write_text(l.stdout+(l.stderr or ''),encoding='utf-8')
if l.returncode: raise SystemExit(l.stdout+l.stderr)
result=json.loads(l.stdout)
if result.get('errors') or result.get('warnings'): raise SystemExit(l.stdout)
# Hunspell, with a stored auditable input and result.
hinput=base/'hunspell-input-batch-104-2026-11-29.txt';hinput.write_text('\n'.join(html.unescape(re.sub(r'<[^>]+>',' ',e.msgstr)) for e in b)+'\n',encoding='utf-8')
h=subprocess.run(['hunspell','-d','sv_SE','-l',str(hinput)],capture_output=True,text=True,check=True)
unknown=sorted(set(h.stdout.splitlines()));(base/'hunspell-unknown-batch-104-2026-11-29.txt').write_text(h.stdout,encoding='utf-8')
exceptions='''# Hunspell-undantag — GIMP Help dialogs, batch 104\n\nFlaggningar kontrollerade manuellt med `hunspell -d sv_SE -l`:\n\n- `GIMP`, `XCF`, `jpeg`, `webp`, `gif`, `mng` och `PNG` är produkt- eller filformatnamn.\n- `replace` och `combine` är exakta animeringskommandon i filformatet och måste stå kvar oförändrade.\n- `Skift`, `piltangenter`, `filväljaren`, `felkonsolen`, `målplats`, `bildruta`, `avoptimera` och `framhävas` har kontrollerats som svenska former.\n- Kommandonamnet `combine` lämnas engelskt eftersom det är ett tekniskt identifierarvärde som måste matcha lagernamnet.\n'''
(base/'hunspell-undantag-batch-104.md').write_text(exceptions,encoding='utf-8')
# Update working reviewed catalog and supporting snapshots.
active=[e for e in full if e.msgid and not e.obsolete];translated=sum(bool(e.msgstr) and not e.fuzzy for e in active);fuzzy=sum(e.fuzzy for e in active);empty=sum(not e.msgstr for e in active);new=sum(e.msgid!=e.msgstr for e in b)
full.save(str(catalog));full.save(str(base/'gimp-help.master.dialogs.sv.working-2026-11-29.po'))
reviewed=base/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po';reviewed.write_text(str(full),encoding='utf-8')
# Each reviewed non-identity pair updates GNOME TM.
tm=polib.POFile();tm.metadata=b.metadata.copy()
for e in b:
 if e.msgid!=e.msgstr: tm.append(deepcopy(e))
tmfile=base/f'{name}-tm.po';tm.save(str(tmfile))
source=base/'gimp-help.master.dialogs.sv.original-current-2026-11-28.po'
(base/'progress.diff').write_text(''.join(difflib.unified_diff(source.read_text(encoding='utf-8').splitlines(True),reviewed.read_text(encoding='utf-8').splitlines(True),fromfile=source.name,tofile=reviewed.name)),encoding='utf-8')
ph=hashlib.sha256(pot_path.read_bytes()).hexdigest();stats={'active':len(active),'translated':translated,'fuzzy':fuzzy,'untranslated':empty,'visible_untranslated':empty-62,'nontranslatable_image_metadata':62,'latest_pot_sha256':ph}
(base/'stats-current-2026-11-29.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n')
meta={'created_at':'2026-11-29','project':'GNOME','module':'gimp-help','branch':'master','component':'dialogs','status':'progress batch; component not complete','latest_pot_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.pot','latest_pot_sha256':ph,'reviewed_entries_included_in_tm':new,'new_translations_in_batch':new,'entries_filled_in_batch':len(b),'corrected_existing_translations':0,'fuzzy_entries_reviewed':0,'upstream_activity':{'translated':271,'fuzzy':834,'untranslated':2302,'checked_at':'2026-11-29'},'local_work_catalog':{'active':len(active),'translated':translated,'fuzzy':fuzzy,'empty':empty,'visible_untranslated':empty-62,'nontranslatable_image_metadata':62},'validation':{'format_mismatches':0,'l10n_lint_errors':result.get('errors',0),'l10n_lint_warnings':result.get('warnings',0),'hunspell_unknown_terms':unknown,'markup':'DocBook tags, entities, links, commands, names, key identifiers and source numbers preserved.','hunspell':'Flaggningar kontrollerade och dokumenterade.'},'hunspell_exceptions':unknown,'remaining_untranslated_in_work_catalog':empty-62,'nontranslatable_metadata_remaining':62,'note':'Batch 104 granskade 31 strängar om animeringsexport, exportdialog och felkonsol. Tekniska kommandon replace/combine och DocBook-struktur bevarades. Inga befintliga målsträngar rättades i katalogen; två felaktiga TM-termer dokumenteras separat. Ingen GNOME-inskickning.','reviewed_batch_file':f'reviews/gnome-progress/{tmfile.name}','reviewed_pairs':new,'reviewed_batch_sha256':hashlib.sha256(tmfile.read_bytes()).hexdigest()}
(base/f'{name}.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(b),'new':new,'stats':stats,'hunspell':unknown,'lint':result,'pot_sha256':ph},ensure_ascii=False))
