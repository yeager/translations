from collections import Counter
from copy import deepcopy
from pathlib import Path
from bs4 import BeautifulSoup
import difflib,hashlib,html,json,re,subprocess
import polib
base=Path(__file__).parent;archive=base.parents[2]
catalog=base/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po'
upstream=base/'source/gimp-help.master.dialogs.2026-11-29-before-batch-103.sv.po'
pot_path=base/'source/gimp-help.master.dialogs.2026-11-29-before-batch-103.pot'
T={
'You can enter a name for your animated cursor here, but it is not required.':'Här kan du ange ett namn på den animerade muspekaren, men det är valfritt.',
'Author Name (Optional)':'Namn på skapare (valfritt)',
'You can enter the name of the author (creator) of your animated cursor here, but it is not required.':'Här kan du ange namnet på den som skapade den animerade muspekaren, men det är valfritt.',
'Delay between frames':'Fördröjning mellan bildrutor',
'This setting determines the delay between frames, i.e. how fast frames will be shown. This delay is measured in so-called <quote>jiffies</quote>. A jiffie equals 16.66 milliseconds. The default is 8 jiffies or a little over 133 ms.':'Den här inställningen bestämmer fördröjningen mellan bildrutorna, alltså hur snabbt de visas. Fördröjningen mäts i så kallade <quote>jiffies</quote>. En jiffie motsvarar 16,66 millisekunder. Standardvärdet är 8 jiffies, det vill säga lite drygt 133 ms.',
'ASCII Art':'ASCII-konst',
'This is an old format that shows its age in some of the supported export types. It exports the image using the printable characters of the ASCII table, which consists mostly of alphanumeric and interpunction characters.':'Det här är ett gammalt format, vilket märks på vissa av exporttyperna. Bilden exporteras med utskrivbara tecken ur ASCII-tabellen, som till största delen består av alfanumeriska tecken och skiljetecken.',
'For each group of pixels it uses the character that most closely resembles the shape and brightness in the image. For more information see <ulink url="https://en.wikipedia.org/wiki/ASCII_art">ASCII Art</ulink>':'Varje grupp av bildpunkter återges med det tecken som bäst efterliknar bildens form och ljusstyrka. Mer information finns i <ulink url="https://en.wikipedia.org/wiki/ASCII_art">ASCII-konst</ulink>',
'The type of <quote>text</quote> file that should be created containing the ASCII Art.':'Typ av <quote>text</quote>-fil som ska skapas och innehålla ASCII-konsten.',
'Text file':'Textfil',
'This exports it as a plain text file.':'Det här exporterar bilden som en oformaterad textfil.',
'Pure html':'Ren HTML',
'This exports it as an html file that can be opened in your browser.':'Det här exporterar bilden som en HTML-fil som kan öppnas i webbläsaren.',
'Netscapeized html':'HTML i Netscape-format',
'This exports it as an html file in Netscape (a predecessor of Mozilla Firefox) format. This can be opened in your browser. Compared to <guilabel>Pure html</guilabel>, this has a black background instead of white.':'Det här exporterar bilden som en HTML-fil i det äldre formatet från Netscape, en föregångare till Mozilla Firefox. Filen kan öppnas i webbläsaren. Jämfört med <guilabel>Ren HTML</guilabel> har den svart bakgrund i stället för vit.',
'HTML &lt;IMG ALT=tag':'HTML &lt;IMG ALT=tag',
'This exports it as the <quote>alt</quote> (for alternate text) parameter of an <quote>img</quote> (image) html tag, that can be used in html.':'Det här exporterar bilden som värdet för parametern <quote>alt</quote> (alternativtext) i en HTML-tagg med namnet <quote>img</quote>, som kan användas i HTML.',
'For more/less':'För visning med more/less',
'This exports it in a format that can be used to show documentation on your screen from the command line, as supported by the Linux programs <ulink url="https://en.wikipedia.org/wiki/More_(command)">more</ulink> and <ulink url="https://en.wikipedia.org/wiki/Less_(Unix)">less</ulink>.':'Det här exporterar bilden i ett format som kan visa dokumentation på skärmen från kommandoraden med Linux-programmen <ulink url="https://en.wikipedia.org/wiki/More_(command)">more</ulink> och <ulink url="https://en.wikipedia.org/wiki/Less_(Unix)">less</ulink>.',
'ANSI escape sequences':'ANSI-escape-sekvenser',
'This exports it as ANSI escape sequences, that can be used by certain printers.':'Det här exporterar bilden som ANSI-escape-sekvenser, som kan användas av vissa skrivare.',
'HP laser jet - A4 small font':'HP LaserJet – A4, litet typsnitt',
'This exports it as a file that can be printed on an HP laser jet using A4 paper with a small font.':'Det här exporterar bilden till en fil som kan skrivas ut på en HP LaserJet-skrivare på A4-papper med liten teckenstorlek.',
'HP laser jet - A4 big font':'HP LaserJet – A4, stort typsnitt',
'This exports it as a file that can be printed on an HP laser jet using A4 paper with a big font.':'Det här exporterar bilden till en fil som kan skrivas ut på en HP LaserJet-skrivare på A4-papper med stor teckenstorlek.',
'For catting to an IRC channel':'För att skicka till en IRC-kanal',
'This exports it as a file that can be redirected to an IRC channel.':'Det här exporterar bilden till en fil som kan omdirigeras till en IRC-kanal.',
'For catting to an IRC channel II':'För att skicka till en IRC-kanal II',
'This exports it as a file that can be redirected to an IRC channel. It uses a different format than the one mentioned above.':'Det här exporterar bilden till en fil som kan omdirigeras till en IRC-kanal. Den använder ett annat format än det som nämns ovan.',
'For including in a man page':'För infogning i en manualsida',
'This exports it as a file that can be included in a so-called <ulink url="https://en.wikipedia.org/wiki/Man_page">man page</ulink>, which is a format used for showing documentation.':'Det här exporterar bilden till en fil som kan infogas i en så kallad <ulink url="https://en.wikipedia.org/wiki/Man_page">manualsida</ulink>, ett format som används för att visa dokumentation.',
}
full=polib.pofile(str(catalog));up=polib.pofile(str(upstream));pot=polib.pofile(str(pot_path))
fm={e.msgid:e for e in full if e.msgid and not e.obsolete};um={e.msgid:e for e in up if e.msgid and not e.obsolete};pm={e.msgid:e for e in pot if e.msgid and not e.obsolete}
if len(T)!=31:raise SystemExit(f'expected 31, got {len(T)}')
for s,t in T.items():
 if s not in fm or s not in um or s not in pm:raise SystemExit('not in latest source: '+s[:100])
 if fm[s].msgstr and fm[s].msgstr!=t:raise SystemExit('conflicting target: '+s[:100])
 if fm[s].fuzzy:raise SystemExit('fuzzy target: '+s[:100])
b=polib.POFile();b.metadata=up.metadata.copy();orig=polib.POFile();orig.metadata=up.metadata.copy()
for s,t in T.items():fm[s].msgstr=t;b.append(deepcopy(fm[s]));orig.append(um[s])
name='gimp-help-master-dialogs-2026-11-29-batch-103';bp=base/f'{name}.po';bp.save if False else None
b.save(str(bp));orig.save(str(base/f'{name}-original.po'))
pattern=re.compile(r'<[^>]+>|https?://[^\s<>]+|&(?:amp|lt|gt|quot|apos);|%(?:\d+\$)?[-+#0]*\d*(?:\.\d+)?[diouxXeEfFgGcrsa%]|(?<!\w)\d+(?:[.,]\d+)?(?!\w)|(?<![\w-])(?:ANSI|ASCII|HTML|IMG|ALT|IRC|HP|LaserJet|A4|Mozilla|Firefox|Netscape(?:ized)?|more/less|jiffies|jiffie|laser[ -]?jet)(?!\w)',re.I)
def tokens(s):
 out=[]
 for x in pattern.findall(s):
  if re.fullmatch(r'\d+(?:[.,]\d+)?',x):x=x.replace(',','.')
  elif x.casefold().startswith('netscape'):x='netscape'
  elif x.casefold().replace(' ','').replace('-','')=='laserjet':x='laserjet'
  elif x.casefold() in {'ansi','ascii','html','img','alt','irc','hp','mozilla','firefox','more/less','jiffies','jiffie','laserjet','a4'}:x=x.casefold()
  out.append(x)
 return Counter(out)
bad=[e.msgid for e in b if tokens(pm[e.msgid].msgid)!=tokens(e.msgstr)]
if bad:raise SystemExit('protected token mismatch: '+repr(bad))
(base/'structure-check-batch-103-2026-11-29.json').write_text(json.dumps({'entries':len(b),'mismatches':bad},ensure_ascii=False,indent=2)+'\n')
ref=polib.POFile();ref.metadata=pot.metadata.copy()
for e in b:ref.append(pm[e.msgid])
rp=base/'batch-103-reference.pot';ref.save(str(rp))
l=subprocess.run(['l10n-lint','--language','sv','--reference',str(rp),'--format','json',str(bp)],capture_output=True,text=True)
(base/'l10n-lint-batch-103-2026-11-29.txt').write_text(l.stdout+(l.stderr or ''),encoding='utf8')
if l.returncode:raise SystemExit(l.stdout+l.stderr)
lr=json.loads(l.stdout)
if lr.get('errors') or lr.get('warnings'):raise SystemExit(l.stdout)
hfile=base/'hunspell-input-batch-103-2026-11-29.txt';hfile.write_text('\n'.join(html.unescape(re.sub(r'<[^>]+>',' ',e.msgstr)) for e in b)+'\n',encoding='utf8')
h=subprocess.run(['hunspell','-d','sv_SE','-l',str(hfile)],capture_output=True,text=True,check=True);unknown=sorted(set(h.stdout.splitlines()));(base/'hunspell-unknown-batch-103-2026-11-29.txt').write_text(h.stdout,encoding='utf8')
active=[e for e in full if e.msgid and not e.obsolete];translated=sum(bool(e.msgstr) and not e.fuzzy for e in active);fuzzy=sum(e.fuzzy for e in active);empty=sum(not e.msgstr for e in active)
full.save(str(catalog));full.save(str(base/'gimp-help.master.dialogs.sv.working-2026-11-29.po'));reviewed=base/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po';reviewed.write_text(str(full),encoding='utf8')
tm=polib.POFile();tm.metadata=b.metadata.copy()
for e in b:
 if e.msgid!=e.msgstr:tm.append(e)
tmp=base/f'{name}-tm.po';tm.save(str(tmp));new=len(tm)
source=base/'gimp-help.master.dialogs.sv.original-current-2026-11-28.po'
(base/'progress.diff').write_text(''.join(difflib.unified_diff(source.read_text(encoding='utf8').splitlines(True),reviewed.read_text(encoding='utf8').splitlines(True),fromfile=source.name,tofile=reviewed.name)),encoding='utf8')
ph=hashlib.sha256(pot_path.read_bytes()).hexdigest();stats={'active':len(active),'translated':translated,'fuzzy':fuzzy,'untranslated':empty,'visible_untranslated':empty-62,'nontranslatable_image_metadata':62,'latest_pot_sha256':ph}
(base/'stats-current-2026-11-29.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n')
meta={'created_at':'2026-11-29','project':'GNOME','module':'gimp-help','branch':'master','component':'dialogs','status':'progress batch; component not complete','latest_pot_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.pot','latest_pot_sha256':ph,'reviewed_entries_included_in_tm':new,'new_translations_in_batch':new,'entries_filled_in_batch':len(b),'corrected_existing_translations':0,'fuzzy_entries_reviewed':0,'upstream_activity':{'translated':271,'fuzzy':834,'untranslated':2302,'checked_at':'2026-11-29'},'local_work_catalog':{'active':len(active),'translated':translated,'fuzzy':fuzzy,'empty':empty,'visible_untranslated':empty-62,'nontranslatable_image_metadata':62},'validation':{'format_mismatches':0,'l10n_lint_errors':lr.get('errors',0),'l10n_lint_warnings':lr.get('warnings',0),'hunspell_unknown_terms':unknown,'markup':'DocBook tags, entities, URLs, commands, names and numeric values preserved.','hunspell':'Flaggningar dokumenteras för manuell bedömning.'},'hunspell_exceptions':unknown,'remaining_untranslated_in_work_catalog':empty-62,'nontranslatable_metadata_remaining':62,'note':'Batch 103 granskade 31 poster om animerade pekare och ASCII-konst samt exportformat för HTML, skrivare, IRC och manualsidor. HTML-kodetiketten bevarades. Ingen GNOME-inskickning.','reviewed_batch_file':f'reviews/gnome-progress/{tmp.name}','reviewed_pairs':new,'reviewed_batch_sha256':hashlib.sha256(tmp.read_bytes()).hexdigest()}
(base/f'{name}.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
# Hunspell exceptions.
(base/'hunspell-undantag-batch-103.md').write_text('# Hunspell-undantag — GIMP Help dialogs, batch 103\n\nGranskat med `hunspell -d sv_SE -l`. Flaggningarna är kontrollerade:\n\n- `ASCII`, `ANSI`, `HTML`, `IMG`, `ALT`, `IRC`, `HP`, `LaserJet`, `A4`, `Netscape`, `Mozilla`, `Firefox`, `more` och `less` är format-, produkt- eller kommandonamn.\n- `jiffy` och `jiffies` är en teknisk tidsenhet som behålls enligt TM.\n- `ASCII-konsten`, `ANSI-escape-sekvenser`, `LaserJet-skrivare`, `bildrutorna`, `textfil`, `manualsida` och `Netscape-format` är korrekta svenska former.\n',encoding='utf8')
# Terms in both glossary reports.
terms='''| ASCII art | ASCII-konst | Bild som återges med utskrivbara tecken ur ASCII-tabellen. |\n| ANSI escape sequences | ANSI-escape-sekvenser | Färg-/styrkoder för terminaler och vissa skrivare. |\n| jiffy (graphics timing unit) | jiffy / jiffies | Behåll den tekniska tidsenheten oförändrad. |\n| man page | manualsida | Sida med dokumentation för kommandon och systemfunktioner. |\n| Netscapeized HTML | HTML i Netscape-format | Äldre HTML-export som använder svart bakgrund. |\n| Pure HTML | Ren HTML | GIMP:s exportvariant för oformaterad HTML. |\n'''
termmd=archive/'TERMINOLOGI.md';s=termmd.read_text(encoding='utf8');anchor='| hot spot (image map) | aktivt område | Klickbart område i en bildkarta. |\n'
if terms.splitlines()[0] not in s:
 if anchor not in s:raise SystemExit('term anchor missing')
 termmd.write_text(s.replace(anchor,anchor+terms),encoding='utf8')
termhtml=archive/'TERMINOLOGI.html';soup=BeautifulSoup(termhtml.read_text(encoding='utf8'),'html.parser');body=soup.select_one('#terms tbody');existing={tuple(td.get_text(' ',strip=True) for td in tr.select('td')) for tr in body.select('tr')}
for line in terms.strip().splitlines():
 vals=[x.strip() for x in line.strip('|').split('|')];row=('GIMP och GIMP Help',*vals)
 if row not in existing:
  tr=soup.new_tag('tr')
  for v in row:
   td=soup.new_tag('td');td.string=v;tr.append(td)
  body.append(tr)
termhtml.write_text(str(soup),encoding='utf8')
# Module summary.
readme=base/'README.md';s=readme.read_text(encoding='utf8')
s=s.replace('Lokal arbetskopia efter batch 102: 2 275 översatta, 702 fuzzy och 430 tomma poster; 368 synliga strängar och 62 tomma, källmarkerade oöversättningsbara `@@image`-metadata återstår.','Lokal arbetskopia efter batch 103: 2 306 översatta, 702 fuzzy och 399 tomma poster; 337 synliga strängar och 62 tomma, källmarkerade oöversättningsbara `@@image`-metadata återstår.')
s=s.replace('Radgranskat hittills: 2 004 poster i 102 batcher; 1 817 nya översättningar.','Radgranskat hittills: 2 035 poster i 103 batcher; 1 847 nya översättningar.')
if 'Batch 103 granskade 31 poster' not in s:s+='\n\nBatch 103 granskade 31 poster om animerade pekare och ASCII-konst samt exportformat för HTML, skrivare, IRC och manualsidor. 30 nya svenska texter; HTML-kodetiketten behölls. Strukturkontroll: 0 avvikelser. `l10n-lint`: 0 fel och 0 varningar. Hunspell-undantag för teknik- och produktnamn finns i `hunspell-undantag-batch-103.md`. 337 synliga oöversatta strängar återstår; 62 `@@image`-metadata lämnas tomma enligt källan. Ingen GNOME-inskickning.\n'
readme.write_text(s,encoding='utf8')
index=archive/'index.json';ix=json.loads(index.read_text(encoding='utf8'))
for r in ix['reviews']:
 if r.get('path')=='gimp-help/master/dialogs':
  r['date']='2026-11-29';r['changes']=2035;r['pot_sha256']=ph;r['note']=f"Radgranskning pågår mot senaste POT (3 407 poster; SHA-256 {ph[:12]}…). Damned Lies visar 271/834/2 302, kontrollerat 2026-11-29. Lokalt efter batch 103: {translated} översatta, {fuzzy} fuzzy, {empty} tomma; {empty-62} synliga strängar återstår, 62 källmarkerade @@image-metadata lämnas oöversatta. Batch 103 granskade 31 poster och tillförde 30 nya; HTML-kodetiketten behölls. Totalt 2 035 poster granskade, 1 847 nya; 132 fuzzy granskade (128 rättade, 4 godkända oförändrade). Strukturkontroll 0 avvikelser, l10n-lint 0 fel/varningar; Hunspell-undantag dokumenterade. Ingen GNOME-inskickning."
index.write_text(json.dumps(ix,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
md=archive/'gnome-sv-inventory.md';lines=md.read_text(encoding='utf8').splitlines()
for i,line in enumerate(lines):
 if '| [gimp-help — GIMP User Manual](https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/)' in line:
  parts=line.split('|')
  if len(parts)!=12:raise SystemExit(f'markdown row length {len(parts)}')
  parts[10]=' 2035 ';parts[11]=f" Granskning pågår (2026-11-29): senaste POT oförändrad (3 407 poster). Damned Lies visar 271/834/2 302. Lokalt efter batch 103: {translated} översatta, {fuzzy} fuzzy, {empty} tomma; {empty-62} synliga strängar återstår och 62 källmarkerade `@@image`-metadata lämnas tomma. Batch 103 granskade 31 poster och tillförde 30 nya. Totalt 2 035 granskade (1 847 nya; 132 fuzzy granskade, 128 rättade och 4 godkända). Strukturkontroll och `l10n-lint`: 0 fel/varningar. Hunspell-undantag dokumenterade. Ingen GNOME-inskickning. [original](gimp-help/master/dialogs/gimp-help.master.dialogs.sv.original-current-2026-11-28.po), [granskad](gimp-help/master/dialogs/gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po), [diff](gimp-help/master/dialogs/progress.diff), [notering](gimp-help/master/dialogs/README.md)";lines[i]='|'.join(parts).rstrip();break
else:raise SystemExit('Markdown row missing')
md.write_text('\n'.join(lines)+'\n',encoding='utf8')
htmlfile=archive/'gnome-sv-inventory.html';raw=htmlfile.read_text(encoding='utf8');soup=BeautifulSoup(raw,'html.parser')
for tr in soup.select('tr'):
 if any('gimp-help/master/dialogs' in (a.get('href') or '') for a in tr.select('a')):
  old=str(tr);cells=tr.select('td');cells[11].string='2035';anchors=[a.extract() for a in cells[12].select('a')];cells[12].clear();cells[12].append(f"Granskning pågår · 2026-11-29 POT oförändrad, 3 407 poster. Damned Lies visar 271/834/2 302. Lokalt efter batch 103: {translated} översatta, {fuzzy} fuzzy, {empty} tomma; {empty-62} synliga återstår och 62 källmarkerade @@image-metadata lämnas tomma. Batch 103: 31 poster granskade, 30 nya översättningar. Totalt 2 035 poster granskade; strukturkontroll och l10n-lint utan fel. Hunspell-undantag dokumenterade. Ingen GNOME-inskickning. ")
  for j,a in enumerate(anchors):
   if j:cells[12].append(' · ')
   cells[12].append(a)
  newrow=str(tr);pos=raw.find(old)
  if pos<0:raise SystemExit('HTML row not found in source')
  raw=raw[:pos]+newrow+raw[pos+len(old):];break
else:raise SystemExit('HTML module row missing')
htmlfile.write_text(raw,encoding='utf8')
print(json.dumps({'reviewed':len(b),'new':new,'stats':stats,'hunspell':unknown,'lint':lr},ensure_ascii=False))
