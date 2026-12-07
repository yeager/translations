from pathlib import Path
import polib,json,hashlib,re,html,subprocess,difflib
from collections import Counter
root=Path(__file__).parent;work=root/'gimp-help.master.dialogs.sv.working-2026-11-28.po';pot_path=root/'latest-confirmed-2026-11-29.pot'
translations={
'When opening a non-XCF image, some file formats have additional options that can be set to determine how GIMP will open the image. If that is the case, then a new dialog will open. This section will document the dialogs for all file formats that have such an import options dialog.':'När du öppnar en bild som inte är XCF har vissa filformat ytterligare alternativ som avgör hur GIMP öppnar bilden. Om så är fallet öppnas en ny dialogruta. Det här avsnittet beskriver dialogrutorna för alla filformat som har en dialogruta med importalternativ.',
'PDF':'PDF',
'.pdf':'.pdf',
'If you open a PDF file in <acronym>GIMP</acronym>, a dialog opens where you can set how the PDF should be loaded.':'När du öppnar en PDF-fil i <acronym>GIMP</acronym> visas en dialogruta där du kan ange hur PDF-filen ska läsas in.',
'If this is set to <guilabel>Images</guilabel>, then GIMP will open each of the selected pages as a separate image. If it is set to <guilabel>Layers</guilabel>, then GIMP will create one image with each of the selected pages in its own layer.':'Om det här är inställt på <guilabel>Bilder</guilabel> öppnar GIMP varje vald sida som en separat bild. Om det är inställt på <guilabel>Lager</guilabel> skapar GIMP en bild där varje vald sida får ett eget lager.',
'You can select pages by typing one or more page numbers or ranges, separated by commas. For example, <userinput>4-7,9</userinput> selects pages 4, 5, 6, 7, and 9 of the document. The default is to select all of the pages in the document.':'Du kan välja sidor genom att ange ett eller flera sidnummer eller sidintervall, åtskilda med kommatecken. Exempelvis väljer <userinput>4-7,9</userinput> sidorna 4, 5, 6, 7 och 9 i dokumentet. Som standard väljs alla sidor.',
'Width':'Bredd',
'Height':'Höjd',
'The size of the image created is controlled by the <guilabel>Width</guilabel>, <guilabel>Height</guilabel>, and <guilabel>Resolution</guilabel> settings. Each document contains information about its width and height in units of physical length so it is meaningful to set the width or height of the image in pixels or its resolution in pixels per physical unit of length: as you set any of these three parameters, the other two will automatically adjust to match.':'Bildens storlek styrs av inställningarna <guilabel>Bredd</guilabel>, <guilabel>Höjd</guilabel> och <guilabel>Upplösning</guilabel>. Varje dokument innehåller uppgifter om bredd och höjd i fysiska längdenheter, vilket gör det meningsfullt att ange bildens bredd eller höjd i bildpunkter eller upplösningen i bildpunkter per fysisk längdenhet: när du ändrar någon av dessa tre inställningar anpassas de andra två automatiskt.',
'Load in reverse order':'Läs in i omvänd ordning',
'By default the first page is loaded first, meaning it will become the bottom layer. If you check this option, the first page will be loaded last and become the top-most layer.':'Som standard läses den första sidan in först och blir därmed det nedersta lagret. Om du markerar det här alternativet läses den första sidan in sist och blir det översta lagret.',
'Check this box to apply <link linkend="glossary-antialiasing">anti-aliasing</link> to text in the image.':'Markera den här rutan om du vill använda <link linkend="glossary-antialiasing">kantutjämning</link> på text i bilden.',
'Fill transparent areas with white':'Fyll genomskinliga områden med vitt',
'When checked, all transparent areas in PDF pages will be filled with white. When unchecked, transparent areas will stay transparent.':'När alternativet är markerat fylls alla genomskinliga områden på PDF-sidor med vitt. Om det inte är markerat förblir områdena genomskinliga.',
}
p=polib.pofile(str(work));pot=polib.pofile(str(pot_path));b=polib.POFile();b.metadata=p.metadata.copy();r=polib.POFile();r.metadata=pot.metadata.copy()
for m,t in translations.items():
 e=p.find(m);src=pot.find(m)
 if e is None or src is None:raise SystemExit('missing current source '+m[:90])
 if e.msgstr and 'fuzzy' not in e.flags:raise SystemExit('already translated '+m[:90])
 e.msgstr=t;e.flags=[f for f in e.flags if f!='fuzzy'];b.append(e);r.append(src)
p.save(str(work));bp=root/'gimp-help-master-dialogs-2026-11-29-batch-69.po';b.save(str(bp));rp=root/'batch-69-reference.pot';r.save(str(rp))
pat=re.compile(r'<[^>]+>|%\([^)]+\)[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|%[0-9]*\$?[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|&(?:amp|lt|gt|quot|apos);')
bad=[m for m,t in translations.items() if Counter(pat.findall(m))!=Counter(pat.findall(t))]
(root/'structure-check-batch-69-2026-11-29.json').write_text(json.dumps({'entries':len(b),'mismatches':bad},ensure_ascii=False,indent=2)+'\n')
if bad:raise SystemExit('protected tokens differ '+repr(bad))
hin=root/'hunspell-input-batch-69-2026-11-29.txt';hin.write_text('\n'.join(html.unescape(re.sub(r'<[^>]+>',' ',e.msgstr)).strip() for e in b)+'\n')
h=subprocess.run(['hunspell','-d','sv_SE','-l',str(hin)],capture_output=True,text=True);unknown=sorted(set(h.stdout.splitlines()));(root/'hunspell-unknown-batch-69-2026-11-29.txt').write_text(h.stdout)
l=subprocess.run(['l10n-lint','--language','sv','--reference',str(rp),'--format','json',str(bp)],capture_output=True,text=True);lr=json.loads(l.stdout);(root/'l10n-lint-batch-69-2026-11-29.json').write_text(json.dumps({'returncode':l.returncode,'stdout':l.stdout,'stderr':l.stderr},ensure_ascii=False,indent=2)+'\n')
allowed=[i for i in lr.get('issues',[]) if i.get('rule')=='number-range-dash' and '<userinput>4-7,9</userinput>' in i.get('context','')]
unexpected=[i for i in lr.get('issues',[]) if i not in allowed]
if lr.get('errors') or unexpected or (l.returncode and not allowed):raise SystemExit(l.stdout)
active=[e for e in p if e.msgid and not e.obsolete];tr=sum(bool(e.msgstr) and not e.fuzzy for e in active);fu=sum('fuzzy' in e.flags for e in active);empty=sum(not e.msgstr for e in active);sha=hashlib.sha256(pot_path.read_bytes()).hexdigest()
meta={'created_at':'2026-11-29','project':'GNOME','module':'gimp-help','branch':'master','component':'dialogs','status':'progress batch; component not complete','latest_pot_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.pot','latest_pot_sha256':sha,'reviewed_entries_included_in_tm':len(b),'new_translations_in_batch':len(b),'corrected_existing_translations':0,'fuzzy_entries_reviewed':0,'upstream_activity':{'translated':271,'fuzzy':834,'untranslated':2302,'checked_at':'2026-11-29'},'local_work_catalog':{'active':len(active),'translated':tr,'fuzzy':fu,'empty':empty,'visible_untranslated':empty-62,'nontranslatable_image_metadata':62},'validation':{'format_mismatches':0,'l10n_lint_errors':lr.get('errors',0),'l10n_lint_warnings':lr.get('warnings',0),'hunspell_unknown_terms':unknown,'markup':'DocBook-taggar, användargränssnittstexter och filformat bevarade; inga avvikelser.','hunspell':'Se dokumenterade undantag.'},'lint_exceptions':[{'rule':'number-range-dash','source':'<userinput>4-7,9</userinput>','reason':'Bokstavligt exempel på användarinmatning; bindestrecket bevaras exakt.'}],'hunspell_exceptions':unknown,'remaining_untranslated_in_work_catalog':empty-62,'nontranslatable_metadata_remaining':62,'note':'Batch 69 fyllde fjorton strängar om PDF-import och sidinställningar. Ingen GNOME-inskickning.','reviewed_batch_file':'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-29-batch-69.po','reviewed_pairs':len(b),'reviewed_batch_sha256':hashlib.sha256(bp.read_bytes()).hexdigest()}
(root/'gimp-help-master-dialogs-2026-11-29-batch-69.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
(root/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-28.po').write_text(work.read_text());orig=(root/'upstream-current-2026-11-29.sv.po').read_text().splitlines(True);new=work.read_text().splitlines(True);(root/'progress.diff').write_text(''.join(difflib.unified_diff(orig,new,fromfile='GNOME aktuell 2026-11-29',tofile='sv granskad 2026-11-29')))
(root/'stats-current-2026-11-29.json').write_text(json.dumps({'active':len(active),'translated':tr,'fuzzy':fu,'untranslated':empty,'visible_untranslated':empty-62,'nontranslatable_image_metadata':62,'latest_pot_sha256':sha},ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(b),'translated',tr,'fuzzy',fu,'empty',empty,'visible_remaining',empty-62,'lint',lr,'hunspell',unknown)
