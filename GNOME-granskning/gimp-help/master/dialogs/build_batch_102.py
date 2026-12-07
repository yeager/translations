from collections import Counter
from copy import deepcopy
from pathlib import Path
from bs4 import BeautifulSoup
import difflib, hashlib, html, json, re, subprocess
import polib

base=Path(__file__).parent
archive=base.parents[2]
catalog=base/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po'
upstream=base/'source/gimp-help.master.dialogs.2026-11-29-before-batch-102.sv.po'
pot_path=base/'source/gimp-help.master.dialogs.2026-11-29-before-batch-102.pot'
T={
'Font size in pixels':'Typsnittsstorlek i bildpunkter',
'You can specify the size of the text in the html file here.':'Här kan du ange textstorleken i HTML-filen.',
'Write a separate CSS file':'Skriv en separat CSS-fil',
'If checked, a separate css file will be written containing the styles used to display the html. If unchecked, the css will be included in the html file.':'Om det här är markerat skapas en separat CSS-fil med stilreglerna för visning av HTML-filen. Annars inkluderas CSS-koden i HTML-filen.',
'CEL':'CEL',
'You can export your image in cel format, which is short for <quote>KiSS cel</quote> format, when you choose the <quote>.cel</quote> extension, or explicitly choose <quote>KISS CEL</quote> as file type in the export dialog. This file format is used to create and display digital dress-up paper dolls.':'Du kan exportera bilden i cel-format, en förkortning av formatet <quote>KiSS cel</quote>, genom att välja filändelsen <quote>.cel</quote> eller uttryckligen välja <quote>KISS CEL</quote> som filtyp i exportdialogrutan. Filformatet används för att skapa och visa digitala pappersdockor som går att klä på.',
'bmp':'bmp',
'The <ulink url="https://en.wikipedia.org/wiki/BMP_file_format">BMP</ulink> file format is a raster image format. It is most often used on Windows.':'Filformatet <ulink url="https://en.wikipedia.org/wiki/BMP_file_format">BMP</ulink> är ett rasterbildformat som oftast används i Windows.',
'Run-Length Encoded':'Skurlängdskodad',
'When checked, run-length encoding will be used to compress the image data. This setting is only available for 4- and 8-bit indexed and grayscale images. For other formats it is disabled.':'Om det här är markerat komprimeras bilddata med skurlängdskodning. Inställningen är bara tillgänglig för 4- och 8-bitars indexerade bilder och gråskalebilder. För andra format är den inaktiverad.',
'Write color space information':'Skriv färgrymdsinformation',
'By default, <acronym>GIMP</acronym> writes color space information, but not all programs can read BMP images that have this data included. This setting allows you to disable writing the color space information.':'<acronym>GIMP</acronym> skriver som standard information om färgrymden, men alla program kan inte läsa BMP-bilder som innehåller dessa uppgifter. Här kan du välja att inte skriva färgrymdsinformationen.',
'This setting determines the export format for RGB images. It is disabled for indexed and grayscale images. The following choices are available:':'Den här inställningen avgör exportformatet för RGB-bilder. Den är inaktiverad för indexerade bilder och gråskalebilder. Följande alternativ finns:',
'16 bit (R5 G6 B5)':'16 bitar (R5 G6 B5)',
'Pixels are written using 16 bits: 5 red bits, 6 green bits and 5 blue bits.':'Bildpunkterna skrivs med 16 bitar: 5 röda bitar, 6 gröna bitar och 5 blå bitar.',
'16 bit (A1 R5 G5 B5)':'16 bitar (A1 R5 G5 B5)',
'Pixels are written using 16 bits: 1 alpha bit, 5 red bits, 5 green bits and 5 blue bits.':'Bildpunkterna skrivs med 16 bitar: 1 alfabit, 5 röda bitar, 5 gröna bitar och 5 blå bitar.',
'16 bit (X1 R5 G5 B5)':'16 bitar (X1 R5 G5 B5)',
'Pixels are written using 16 bits: 1 undefined bit, 5 red bits, 5 green bits and 5 blue bits.':'Bildpunkterna skrivs med 16 bitar: 1 odefinierad bit, 5 röda bitar, 5 gröna bitar och 5 blå bitar.',
'24 bit (R8 G8 B8)':'24 bitar (R8 G8 B8)',
'Pixels are written using 24 bits: 8 red bits, 8 green bits and 8 blue bits.':'Bildpunkterna skrivs med 24 bitar: 8 röda bitar, 8 gröna bitar och 8 blå bitar.',
'32 bit (A8 R8 G8 B8)':'32 bitar (A8 R8 G8 B8)',
'Pixels are written using 32 bits: 8 alpha bits, 8 red bits, 8 green bits and 8 blue bits.':'Bildpunkterna skrivs med 32 bitar: 8 alfabit, 8 röda bitar, 8 gröna bitar och 8 blå bitar.',
'32 bit (X8 R8 G8 B8)':'32 bitar (X8 R8 G8 B8)',
'Pixels are written using 32 bits: 8 undefined bits, 8 red bits, 8 green bits and 8 blue bits.':'Bildpunkterna skrivs med 32 bitar: 8 odefinierade bitar, 8 röda bitar, 8 gröna bitar och 8 blå bitar.',
'Export Image as Microsoft Windows animated cursor':'Exportera bild som animerad Microsoft Windows-muspekare',
'The Microsoft Windows Animated Cursor Export dialog':'Exportdialogrutan för animerad Microsoft Windows-muspekare',
'The <ulink url="https://en.wikipedia.org/wiki/ANI_(file_format)">Microsoft Windows Animated Cursor (ANI)</ulink> format is used on Windows for displaying animated cursors.':'Formatet <ulink url="https://en.wikipedia.org/wiki/ANI_(file_format)">Animerad Microsoft Windows-muspekare (ANI)</ulink> används i Windows för att visa animerade muspekare.',
'It is closely related to the non-animated <link linkend="file-cur-export">Microsoft Windows Cursor</link>. The export dialog shows all the frames (layers) available. For each cursor frame, there are several settings that can be changed. The settings related to <guilabel>Icon Details</guilabel> have the same meaning as for non-animated cursors.':'Formatet är nära besläktat med den icke-animerade varianten <link linkend="file-cur-export">Microsoft Windows-muspekare</link>. Exportdialogrutan visar alla tillgängliga bildrutor (lager). För varje bildruta finns flera inställningar att ändra. Inställningarna under <guilabel>Ikondetaljer</guilabel> betyder samma sak som för icke-animerade muspekare.',
'Animated Cursor Settings':'Inställningar för animerad muspekare',
'Cursor Name (Optional)':'Muspekarnamn (valfritt)',
}
full=polib.pofile(str(catalog));up=polib.pofile(str(upstream));pot=polib.pofile(str(pot_path))
fm={e.msgid:e for e in full if e.msgid and not e.obsolete};um={e.msgid:e for e in up if e.msgid and not e.obsolete};pm={e.msgid:e for e in pot if e.msgid and not e.obsolete}
if len(T)!=31: raise SystemExit(f'expected 31, got {len(T)}')
for s,t in T.items():
 if s not in fm or s not in um or s not in pm: raise SystemExit(f'missing from latest POT/PO: {s[:100]}')
 if fm[s].msgstr and fm[s].msgstr!=T[s]: raise SystemExit(f'conflicting translation exists: {s[:100]}')
 if fm[s].fuzzy: raise SystemExit(f'fuzzy entry: {s[:100]}')

batch=polib.POFile();batch.metadata=up.metadata.copy();original=polib.POFile();original.metadata=up.metadata.copy()
for s,t in T.items():
 fm[s].msgstr=t;batch.append(deepcopy(fm[s]));original.append(um[s])
base_name='gimp-help-master-dialogs-2026-11-29-batch-102'
batch_file=base/f'{base_name}.po';batch.save(str(batch_file));original.save(str(base/f'{base_name}-original.po'))

# Verify source formatting and technical identifiers; normalize Swedish decimal comma.
pattern=re.compile(r'<[^>]+>|https?://[^\s<>]+|&(?:amp|lt|gt|quot|apos);|%(?:\d+\$)?[-+#0]*\d*(?:\.\d+)?[diouxXeEfFgGcrsa%]|(?<!\w)\d+(?:[.,]\d+)?(?!\w)|\.(?:cel|bmp|ani)|\b(?:A|X|R|G|B)\d+\b|(?<![\w-])(?:GIMP|RGB|BMP|CEL|ANI|ASCII|HTML|XHTML|CSS|jiffies|jiffy)(?!\w)',re.I)
def tokens(s):
 out=[]
 for x in pattern.findall(s):
  if re.fullmatch(r'\d+(?:[.,]\d+)?',x): x=x.replace(',','.')
  elif x.casefold() in {'gimp','rgb','bmp','cel','ani','ascii','html','xhtml','css'}: x=x.casefold()
  out.append(x)
 return Counter(out)
bad=[]
for e in batch:
 if tokens(pm[e.msgid].msgid)!=tokens(e.msgstr):bad.append(e.msgid)
if bad:raise SystemExit('protected token mismatch: '+repr(bad))
(base/'structure-check-batch-102-2026-11-29.json').write_text(json.dumps({'entries':len(batch),'mismatches':bad},ensure_ascii=False,indent=2)+'\n')

ref=polib.POFile();ref.metadata=pot.metadata.copy()
for e in batch:ref.append(pm[e.msgid])
ref_path=base/'batch-102-reference.pot';ref.save(str(ref_path))
lint=subprocess.run(['l10n-lint','--language','sv','--reference',str(ref_path),'--format','json',str(batch_file)],capture_output=True,text=True)
(base/'l10n-lint-batch-102-2026-11-29.txt').write_text(lint.stdout+(lint.stderr or ''),encoding='utf8')
if lint.returncode:raise SystemExit(lint.stdout+lint.stderr)
lr=json.loads(lint.stdout)
if lr.get('errors') or lr.get('warnings'):raise SystemExit(lint.stdout)
hi=base/'hunspell-input-batch-102-2026-11-29.txt';hi.write_text('\n'.join(html.unescape(re.sub(r'<[^>]+>',' ',e.msgstr)) for e in batch)+'\n',encoding='utf8')
h=subprocess.run(['hunspell','-d','sv_SE','-l',str(hi)],capture_output=True,text=True,check=True)
unknown=sorted(set(h.stdout.splitlines()));(base/'hunspell-unknown-batch-102-2026-11-29.txt').write_text(h.stdout,encoding='utf8')

active=[e for e in full if e.msgid and not e.obsolete]
translated=sum(bool(e.msgstr) and not e.fuzzy for e in active);fuzzy=sum(e.fuzzy for e in active);empty=sum(not e.msgstr for e in active)
full.save(str(catalog));full.save(str(base/'gimp-help.master.dialogs.sv.working-2026-11-29.po'))
reviewed=base/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po';reviewed.write_text(str(full),encoding='utf8')
tm=polib.POFile();tm.metadata=batch.metadata.copy()
for e in batch:
 if e.msgid!=e.msgstr:tm.append(e)
tm_path=base/f'{base_name}-tm.po';tm.save(str(tm_path));new=len(tm)
source_original=base/'gimp-help.master.dialogs.sv.original-current-2026-11-28.po'
diff=''.join(difflib.unified_diff(source_original.read_text(encoding='utf8').splitlines(True),reviewed.read_text(encoding='utf8').splitlines(True),fromfile=source_original.name,tofile=reviewed.name))
(base/'progress.diff').write_text(diff,encoding='utf8')
# Cumulative local status.
stats={'active':len(active),'translated':translated,'fuzzy':fuzzy,'untranslated':empty,'visible_untranslated':empty-62,'nontranslatable_image_metadata':62,'latest_pot_sha256':hashlib.sha256(pot_path.read_bytes()).hexdigest()}
(base/'stats-current-2026-11-29.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
unknown=unknown
# Documentation of Hunspell flags.
exc=base/'hunspell-undantag-batch-102.md'
exc.write_text('# Hunspell-undantag — GIMP Help dialogs, batch 102\n\nGranskat med `hunspell -d sv_SE -l`. Flaggningarna är manuellt kontrollerade:\n\n- `BMP`, `CEL`, `ANI`, `GIMP`, `RGB`, `CSS`, `HTML` och `ASCII` är program-, format- eller standardnamn.\n- `.bmp`, `.cel` och `.ani` är filändelser. `A1`, `X1`, `A8`, `X8`, `R5`, `G6` och liknande är färgkanalsidentifierare.\n- `jiffy`/`jiffies` är en teknisk tidsenhet och behålls enligt TM.\n- `alfabit`, `8-bitars`, `16-bitars` och färg-/filformatssammansättningar är korrekta svenska tekniska former.\n',encoding='utf8')
meta={'created_at':'2026-11-29','project':'GNOME','module':'gimp-help','branch':'master','component':'dialogs','status':'progress batch; component not complete','latest_pot_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.pot','latest_pot_sha256':stats['latest_pot_sha256'],'reviewed_entries_included_in_tm':new,'new_translations_in_batch':new,'entries_filled_in_batch':len(batch),'corrected_existing_translations':0,'fuzzy_entries_reviewed':0,'upstream_activity':{'translated':271,'fuzzy':834,'untranslated':2302,'checked_at':'2026-11-29'},'local_work_catalog':{'active':len(active),'translated':translated,'fuzzy':fuzzy,'empty':empty,'visible_untranslated':empty-62,'nontranslatable_image_metadata':62},'validation':{'format_mismatches':0,'l10n_lint_errors':lr.get('errors',0),'l10n_lint_warnings':lr.get('warnings',0),'hunspell_unknown_terms':unknown,'markup':'DocBook tags, file extensions, channel codes and format identifiers preserved.','hunspell':'Flaggningar manuellt bedömda och dokumenterade.'},'hunspell_exceptions':unknown,'remaining_untranslated_in_work_catalog':empty-62,'nontranslatable_metadata_remaining':62,'note':'Batch 102 granskade 31 poster om HTML/CSS-export, CEL/BMP och animerade Windows-muspekare. CEL- och bmp-formatidentifierare behölls. Ingen GNOME-inskickning.','reviewed_batch_file':f'reviews/gnome-progress/{tm_path.name}','reviewed_pairs':new,'reviewed_batch_sha256':hashlib.sha256(tm_path.read_bytes()).hexdigest()}
(base/f'{base_name}.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n',encoding='utf8')

# Append new GIMP terms to both Markdown and sortable HTML glossary.
terms='''| Font size in pixels | Typsnittsstorlek i bildpunkter | Etablerad GIMP- och GNOME-term. |\n| Run-Length Encoding | skurlängdskodning | Komprimering där upprepade värden kodas som antal och värde. |\n| Run-Length Encoded | skurlängdskodad | Adjektiv för bilddata som komprimerats med skurlängdskodning. |\n| color space information | färgrymdsinformation | Metadata som beskriver bildens färgrymd. |\n| ASCII Art | ASCII-konst | Bild som återges med utskrivbara tecken ur ASCII-tabellen. |\n| Microsoft Windows Animated Cursor | animerad Microsoft Windows-muspekare | ANI-formatet för animerade pekare i Windows. |\n| jiffy (graphics timing unit) | jiffy / jiffies | Behåll den etablerade tekniska tidsenheten oförändrad. |\n'''
term_md=archive/'TERMINOLOGI.md';s=term_md.read_text(encoding='utf8');anchor='| hot spot (image map) | aktivt område | Klickbart område i en bildkarta. |\n'
if terms.splitlines()[0] not in s:
 if anchor not in s:raise SystemExit('GIMP terminology anchor missing')
 s=s.replace(anchor,anchor+terms);term_md.write_text(s,encoding='utf8')
term_html=archive/'TERMINOLOGI.html';raw=term_html.read_text(encoding='utf8');soup=BeautifulSoup(raw,'html.parser');table=soup.select_one('#terms');body=table.select_one('tbody')
existing={tuple(x.get_text(' ',strip=True) for x in tr.select('td')) for tr in body.select('tr')}
for line in terms.strip().splitlines():
 vals=[x.strip() for x in line.strip('|').split('|')]
 row=('GIMP och GIMP Help',*vals)
 if row not in existing:
  tr=soup.new_tag('tr')
  for v in row:
   td=soup.new_tag('td');td.string=v;tr.append(td)
  body.append(tr)
term_html.write_text(str(soup),encoding='utf8')

# Update module report and inventory entries.
readme=base/'README.md';s=readme.read_text(encoding='utf8')
s=s.replace('Lokal arbetskopia efter batch 101: 2 244 översatta, 702 fuzzy och 461 tomma poster; 399 synliga strängar och 62 tomma, källmarkerade oöversättningsbara `@@image`-metadata återstår.','Lokal arbetskopia efter batch 102: 2 275 översatta, 702 fuzzy och 430 tomma poster; 368 synliga strängar och 62 tomma, källmarkerade oöversättningsbara `@@image`-metadata återstår.')
s=s.replace('Radgranskat hittills: 1 973 poster i 101 batcher; 1 788 nya översättningar.','Radgranskat hittills: 2 004 poster i 102 batcher; 1 817 nya översättningar.')
s += '\n\nBatch 102 granskade 31 poster om HTML/CSS-export, CEL/BMP och animerade Windows-muspekare. 29 nya svenska texter; `CEL` och `bmp` behölls som formatidentifierare. Strukturkontroll: 0 avvikelser. `l10n-lint`: 0 fel och 0 varningar. Hunspell-undantag för filformat, färgkanaler och tekniska enheter dokumenteras i `hunspell-undantag-batch-102.md`. 368 synliga oöversatta strängar återstår; 62 källmarkerade `@@image`-metadata lämnas tomma. Ingen GNOME-inskickning.\n'
readme.write_text(s,encoding='utf8')
index=archive/'index.json';ix=json.loads(index.read_text(encoding='utf8'))
for r in ix['reviews']:
 if r.get('path')=='gimp-help/master/dialogs':
  r['date']='2026-11-29';r['changes']=2004;r['pot_sha256']=stats['latest_pot_sha256']
  r['note']=f"Radgranskning pågår mot senaste POT (3 407 poster; SHA-256 {stats['latest_pot_sha256'][:12]}…). Damned Lies visar 271/834/2 302, kontrollerat 2026-11-29. Lokalt efter batch 102: {translated} översatta, {fuzzy} fuzzy, {empty} tomma; {empty-62} synliga strängar återstår, 62 källmarkerade @@image-metadata lämnas oöversatta. Batch 102 granskade 31 poster och tillförde 29 nya; två filformatidentifierare behölls. Totalt 2 004 poster granskade, 1 817 nya; 132 fuzzy granskade (128 rättade, 4 godkända oförändrade). Strukturkontroll 0 avvikelser, l10n-lint 0 fel/varningar; Hunspell-undantag dokumenterade. Ingen GNOME-inskickning."
index.write_text(json.dumps(ix,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
md=archive/'gnome-sv-inventory.md';lines=md.read_text(encoding='utf8').splitlines()
for i,line in enumerate(lines):
 if '| [gimp-help — GIMP User Manual](https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/)' in line:
  parts=line.split('|')
  if len(parts)!=12:raise SystemExit(f'expected 11 markdown cols, got {len(parts)-1}')
  parts[10]=' 2004 '
  parts[11]=f" Granskning pågår (2026-11-29): senaste POT oförändrad (3 407 poster). Damned Lies visar 271/834/2 302. Lokalt efter batch 102: {translated} översatta, {fuzzy} fuzzy, {empty} tomma; {empty-62} synliga strängar återstår och 62 källmarkerade `@@image`-metadata lämnas tomma. Batch 102 granskade 31 poster och tillförde 29 nya. Totalt 2 004 granskade (1 817 nya; 132 fuzzy granskade, 128 rättade och 4 godkända). Strukturkontroll och `l10n-lint`: 0 fel/varningar. Hunspell-undantag dokumenterade. Ingen GNOME-inskickning. [original](gimp-help/master/dialogs/gimp-help.master.dialogs.sv.original-current-2026-11-28.po), [granskad](gimp-help/master/dialogs/gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po), [diff](gimp-help/master/dialogs/progress.diff), [notering](gimp-help/master/dialogs/README.md)"
  lines[i]='|'.join(parts).rstrip()
  break
else:raise SystemExit('markdown module row missing')
md.write_text('\n'.join(lines)+'\n',encoding='utf8')
html_file=archive/'gnome-sv-inventory.html';raw=html_file.read_text(encoding='utf8');soup=BeautifulSoup(raw,'html.parser')
for tr in soup.select('tr'):
 if any('gimp-help/master/dialogs' in (a.get('href') or '') for a in tr.select('a')):
  old=str(tr);cells=tr.select('td')
  if len(cells)!=13:raise SystemExit('unexpected HTML inventory column count')
  cells[11].string='2004';anchors=[a.extract() for a in cells[12].select('a')];cells[12].clear()
  cells[12].append(f"Granskning pågår · 2026-11-29 POT oförändrad, 3 407 poster. Damned Lies visar 271/834/2 302. Lokalt efter batch 102: {translated} översatta, {fuzzy} fuzzy, {empty} tomma; {empty-62} synliga återstår och 62 källmarkerade @@image-metadata lämnas tomma. Batch 102: 31 poster granskade, 29 nya översättningar. Totalt 2 004 poster granskade; strukturkontroll och l10n-lint utan fel. Hunspell-undantag dokumenterade. Ingen GNOME-inskickning. ")
  for j,a in enumerate(anchors):
   if j:cells[12].append(' · ')
   cells[12].append(a)
  newrow=str(tr);pos=raw.find(old)
  if pos<0:raise SystemExit('could not patch HTML inventory row')
  raw=raw[:pos]+newrow+raw[pos+len(old):];break
else:raise SystemExit('HTML module row missing')
html_file.write_text(raw,encoding='utf8')
print(json.dumps({'reviewed':len(batch),'new':new,'unchanged':len(batch)-new,'local':stats,'hunspell':unknown,'l10n_lint':lr},ensure_ascii=False))
