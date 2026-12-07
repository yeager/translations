from pathlib import Path
import polib, json, hashlib, re, subprocess
from collections import Counter
root=Path('GNOME-granskning/gimp-help/master/dialogs')
work=root/'gimp-help.master.dialogs.sv.working-2026-11-28.po'
translations={
'List of available Themes':'Lista över tillgängliga teman',
'This list shows all themes known to <acronym>GIMP</acronym>. The highlighted theme is the one that is currently active. To see what another theme looks like, click on one of the themes in the list. It will update the interface using the chosen theme as a preview.':'Här visas alla teman som är kända för <acronym>GIMP</acronym>. Det markerade temat är det som används. Klicka på ett annat tema för att förhandsgranska hur gränssnittet ser ut med det temat.',
'Color scheme variant (if available)':'Färgvariant (om tillgänglig)',
'This lists the color scheme variants known to the selected theme. The themes that come with <acronym>GIMP</acronym> have the following variants: <guilabel>Light Colors</guilabel>, <guilabel>Middle Gray</guilabel>, <guilabel>Dark Colors</guilabel> and <guilabel>System Colors</guilabel>.':'Här visas de färgvarianter som finns för det valda temat. Temana som följer med <acronym>GIMP</acronym> har varianterna: <guilabel>Ljusa färger</guilabel>, <guilabel>Mellangrå</guilabel>, <guilabel>Mörka färger</guilabel> och <guilabel>Systemfärger</guilabel>.',
'When <guilabel>System Colors</guilabel> is selected, <acronym>GIMP</acronym> will try to follow your OS theme preference regarding dark mode, if that setting is available on your system.':'Om <guilabel>Systemfärger</guilabel> är valt försöker <acronym>GIMP</acronym> följa operativsystemets inställning för mörkt läge, om den finns.',
'Third-party themes may have other variants, or no variants at all.':'Teman från tredje part kan ha andra färgvarianter eller sakna varianter helt.',
'Override icon sizes set by the theme':'Åsidosätt temats ikonstorlekar',
'Each theme sets the sizes of icons used by <acronym>GIMP</acronym>. Enable this setting to override the size set by the theme, and then adjust the size slider below it, which can be set to values from <guilabel>Small</guilabel> to <guilabel>Huge</guilabel>.':'Varje tema anger storleken på ikonerna i <acronym>GIMP</acronym>. Aktivera den här inställningen för att åsidosätta temats storlek. Justera sedan storleken med skjutreglaget nedanför, från <guilabel>Liten</guilabel> till <guilabel>Enorm</guilabel>.',
"This setting allows you to change the font sizes used in <acronym>GIMP</acronym>'s interface. It can be adjusted in the range from 50% to 200%.":'Med den här inställningen ändrar du teckenstorleken i <acronym>GIMP</acronym>s gränssnitt. Storleken kan ställas in från 50 % till 200 %.',
'Reload Current Theme':'Läs in aktuellt tema igen',
'Clicking this button reloads the current theme.':'Klicka på den här knappen för att läsa in det aktuella temat igen.',
'System Resources':'Systemresurser',
'System Resources Preferences':'Inställningar för systemresurser',
'This page lets you customize the amount of system memory allocated for various purposes. It also allows you to set the size of thumbnail files that GIMP produces.':'På den här sidan kan du anpassa hur mycket systemminne som används för olika ändamål. Du kan också ange storleken på miniatyrbilderna som GIMP skapar.',
'Resource Consumption':'Resursanvändning',
'Minimal number of undo levels':'Minsta antal ångringssteg',
'GIMP allows you to undo most actions by maintaining an <quote>Undo History</quote> for each image, for which a certain amount of memory is allocated. Regardless of memory usage, however, GIMP always permits some minimal number of the most recent actions to be undone: this is the number specified here. See <xref linkend="gimp-concepts-undo"/> for more information about GIMP\'s Undo mechanism.':'GIMP sparar en <quote>Ångringshistorik</quote> för varje bild så att du kan ångra de flesta åtgärder. Historiken använder en viss mängd minne. Oavsett minnesanvändning kan du alltid ångra minst det antal senaste åtgärder som anges här: Läs mer om hur ångring fungerar i <xref linkend="gimp-concepts-undo"/>.',
'Maximum undo memory':'Maximalt minne för ångring',
'This is the amount of undo memory allocated for each image. If the Undo History size exceeds this, the oldest points are deleted, unless this would result in fewer points being present than the minimal number specified above.':'Här anger du hur mycket minne varje bild får använda för att ångra åtgärder. Om historiken överskrider gränsen tas de äldsta stegen bort, så länge det inte innebär att antalet steg blir lägre än minimivärdet ovan.',
'Tile cache size':'Storlek på blockcachen',
'This is the amount of system RAM allocated for GIMP image data. If GIMP requires more memory than this, it begins to swap to disk, which may in some circumstances cause a dramatic slowdown. You are given an opportunity to set this number when you install GIMP, but you can alter it here. See <link linkend="gimp-using-setup-tile-cache">How to Set Your Tile Cache</link> for more information.':'Här anger du hur mycket arbetsminne som får användas för bilddata i GIMP. Om programmet behöver mer minne börjar det växla data till disk, vilket ibland kan göra det mycket långsammare. Du kan ändra värdet här även om du angav det när du installerade GIMP. Läs mer i <link linkend="gimp-using-setup-tile-cache">Ställa in blockcachen</link>.',
'Maximum new image size':'Största storlek för nya bilder',
'This is not a hard constraint: if you try to create a new image larger than the specified size, you are asked to confirm that you really want to do it. This is to prevent you from accidentally creating images much larger than you intend, which can either crash GIMP or cause it to respond verrrrrrrry slowwwwwwwwly.':'Det här är ingen absolut gräns: om du försöker skapa en bild som är större än den angivna storleken får du bekräfta att du verkligen vill fortsätta. Det förhindrar att du av misstag skapar en mycket större bild än tänkt, vilket kan få GIMP att krascha eller bli väldigt långsamt.',
'Swap compression':'Växlingskomprimering',
'This sets the compression method used for tile data stored in the swap. Compression can both reduce the swap size, and increase its speed, by minimizing input and output. Values are <guilabel>best performance</guilabel> (the default), <guilabel>balanced</guilabel>, and <guilabel>best compression</guilabel>, or <guilabel>none</guilabel> to disable compression altogether.':'Här väljer du komprimeringsmetod för blockdata som lagras i växlingsutrymmet. Komprimering minskar mängden data som behöver läsas och skrivas, vilket både kan spara utrymme och öka hastigheten. Välj <guilabel>Bästa prestanda</guilabel> (standard), <guilabel>Balanserad</guilabel>, <guilabel>Bästa komprimering</guilabel> eller <guilabel>Ingen</guilabel> för att stänga av komprimeringen.',
'Number of threads to use':'Antal trådar att använda',
'Multi-threading allows making use of multiple cores for processing. Not all features make use of that for the moment. A point of interest is that multi-threading happens through GEGL processing, but also in GIMP core itself, for instance to separate painting from display.':'Flertrådsbearbetning gör att flera processorkärnor kan användas samtidigt. Än så länge utnyttjar inte alla funktioner detta. Flertrådsbearbetning sker både i GEGL och i själva GIMP-kärnan, till exempel för att skilja målning från visning.',
}
p=polib.pofile(str(work)); selected=[]
for e in p:
 if e.msgid in translations:
  if e.msgid in selected: raise ValueError('duplicate id')
  selected.append(e.msgid); e.msgstr=translations[e.msgid]; e.flags=[x for x in e.flags if x!='fuzzy']
if set(selected)!=set(translations): raise SystemExit('Missing/duplicate: '+repr(set(translations)-set(selected)))
p.save(str(work))
# batch catalog preserve entries and source lines
batch=polib.POFile(); batch.metadata=p.metadata.copy(); batch.metadata['Language']='sv'; batch.metadata['Content-Type']='text/plain; charset=UTF-8'
for msgid in translations:
 e=p.find(msgid); batch.append(e)
batch_path=root/'gimp-help-master-dialogs-2026-11-28-batch-13.po'; batch.save(str(batch_path))
# POT reference from canonical source
pot_src=polib.pofile(str(root/'latest-confirmed-2026-11-28.pot'))
ref=polib.POFile(); ref.metadata=pot_src.metadata.copy()
for msgid in translations:
 e=pot_src.find(msgid)
 if e is None: raise SystemExit('not in current POT '+msgid[:50])
 ref.append(e)
ref.save(str(root/'batch-13-reference.pot'))
# placeholder/markup token parity, entities preserved; percent literal excluded, references/URLs/percent tokens are directly protected
import html
protected=re.compile(r'<[^>]+>|%\([^)]+\)[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|%[0-9]*\$?[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|&(?:amp|lt|gt|quot|apos);')
problems=[]
for msgid in translations:
 a=Counter(protected.findall(msgid)); b=Counter(protected.findall(translations[msgid]))
 if a!=b: problems.append({'id':msgid,'source':list(a.elements()),'target':list(b.elements())})
(root/'structure-check-batch-13-2026-11-28.json').write_text(json.dumps({'entries':len(translations),'mismatches':problems},ensure_ascii=False,indent=2)+'\n')
if problems: raise SystemExit('format mismatch')
# Write hunspell input with markup stripped
plain=[]
for s in translations.values():
 s=re.sub(r'<[^>]+>',' ',s); s=html.unescape(s); plain.append(s)
hin=root/'hunspell-input-batch-13-2026-11-28.txt'; hin.write_text('\n'.join(plain)+'\n')
proc=subprocess.run(['hunspell','-d','sv_SE','-l',str(hin)],text=True,capture_output=True)
(root/'hunspell-unknown-batch-13-2026-11-28.txt').write_text(proc.stdout)
# Run lint against current POT extract.
proc=subprocess.run(['l10n-lint','--language','sv','--reference',str(root/'batch-13-reference.pot'),'--format','json',str(batch_path)],text=True,capture_output=True)
(root/'l10n-lint-batch-13-2026-11-28.json').write_text(json.dumps({'returncode':proc.returncode,'stdout':proc.stdout,'stderr':proc.stderr},ensure_ascii=False,indent=2)+'\n')
# save batch metadata and full diff
meta={'created_at':'2026-11-28','project':'GNOME','module':'gimp-help','branch':'master','component':'dialogs','status':'progress batch; component not complete','latest_pot_sha256':hashlib.sha256((root/'latest-confirmed-2026-11-28.pot').read_bytes()).hexdigest(),'reviewed_entries_included_in_tm':len(translations),'new_translations_in_batch':sum(bool(next(e for e in p if e.msgid==m).msgstr) for m in translations),'fuzzy_entries_reviewed':1,'corrected_existing_translations':1,'upstream_activity':{'translated':271,'fuzzy':834,'untranslated':2302},'local_work_catalog':{'active':3407,'translated':None,'fuzzy':None,'untranslated':None},'validation':{'format_mismatches':len(problems),'hunspell_unknown':proc.returncode if False else None},'remaining_untranslated_in_work_catalog':None,'note':'Batch 13 översatte temainställningar och systemresurser. GIMP-a11y-terminologi följer hjälpmedel. Inget har skickats till GNOME.'}
meta['reviewed_batch_file']=str(batch_path); meta['reviewed_pairs']=len(translations)
(root/'gimp-help-master-dialogs-2026-11-28-batch-13.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
print('entries',len(translations),'structure',len(problems),'hunspell unknown:',proc.stdout[:500])
