from pathlib import Path
import json,hashlib,re,difflib,xml.etree.ElementTree as ET
import polib
R=Path.cwd();B=R/'reviews/gnome-progress/batch-228';keys=json.loads((R/'reviews/gnome-progress/gimp-help-master-dialogs-unreviewed-2026-11-30.json').read_text())['remaining'][:20]
translations=[
'Ikonen med två pilar byter plats på förgrunds- och bakgrundsfärgen. Längst ned till vänster om ikonen, under färgrutan för förgrunden, finns en yta med två små, delvis överlappande rutor: en svart och en vit. Klicka på rutorna för att återställa förgrundsfärgen till svart och bakgrundsfärgen till vitt.',
'Typ av <quote>text</quote>-fil som ska skapas för ASCII-konsten.',
'Värdena i fälten <guilabel>X-upplösning</guilabel> och <guilabel>Y-upplösning</guilabel> gäller främst utskrift: de påverkar inte bildens storlek i bildpunkter, men kan avgöra dess fysiska storlek vid utskrift. Värdena för X- och Y-upplösning avgör hur bildpunkter omvandlas till andra måttenheter, till exempel millimeter eller tum.',
'Därefter finns en valfri kanal som heter <guilabel>Alfa</guilabel>. Den visar genomskinlighetsvärdet för varje bildpunkt (se <link linkend="glossary-alpha-channel">Alfakanal</link> i ordlistan). En miniatyrbild framför kanalen visar genomskinligheten i gråskala: vitt är ogenomskinligt och synligt, medan svart är genomskinligt och osynligt. Om du skapar en bild utan genomskinlighet finns ingen alfakanal, men du kan lägga till den från snabbmenyn i dialogrutan <link linkend="gimp-layer-dialog">Lager</link>. Om bilden har fler än ett lager skapar <acronym>GIMP</acronym> också automatiskt en alfakanal.',
'Det finns flera alternativ:',
'Det finns flera sätt att initiera en markeringsmask. <placeholder-1/>',
'Bara en pensel kan vara aktiv åt gången. Markera en pensel i listan eller rutnätet för att aktivera den. Namnet på den aktiva penseln visas direkt ovanför pensellistan. En markeringsram runt förhandsvisningen visar också vilken pensel som är aktiv, men den kan vara svår att se beroende på temat. När ett målarverktyg som använder penslar är aktivt kan du ange penselns storlek, vinkel, mellanrum och andra egenskaper i <link linkend="gimp-tools-paint-options">dialogrutan Verktygsalternativ</link>.',
'Ett känt problem i Windows gör att det inte går att växla mellan enheter. Därför visas alla ändringar av inställningar för enheten <guilabel>Virtual Core Pointer</guilabel>.',
'<acronym>GIMP</acronym> har begränsat stöd för att skapa animeringar. Vid export antas varje lager i bilden motsvara en bildruta i animeringen. Export till animeringar stöder vanligtvis inte lagergrupper, så undvik dem om du vill skapa en animering.',
'De här knapparna växlar mellan stående och liggande läge. De byter plats på värdena för <guilabel>Bredd</guilabel> och <guilabel>Höjd</guilabel>. Om X- och Y-upplösningarna skiljer sig åt (under Avancerade alternativ) byts även dessa värden. Till höger visas bildstorlek, bildupplösning och färgrymd.',
'Kommandona motsvarar knapparna längst ned i dialogrutan och förklaras där.',
'Alla dessa kommandon utom <guilabel>Redigera kanalattribut…</guilabel> fungerar även när flera kanaler är markerade.',
'De här värdena anger förskjutningen från det nedre vänstra hörnet.',
'De här inställningarna avgör bildens storlek och position.',
'Värdena anger positionen för muspekarens aktiva punkt.',
'Det här öppnar <link linkend="gimp-brush-editor-dialog">penselredigeraren</link>. Knappen öppnar redigeraren för den valda penseln, men du kan bara ändra parametriska penslar. De känns igen på det blå hörnet längst ned till höger i förhandsvisningen. För andra penseltyper visar redigeraren bara en förhandsvisning utan möjlighet att ändra penseln.',
'Vinkeln mäts medurs från penselns breddriktning (vanligtvis vågrät) i förhållande till vågrätt läge. När värdet ökar vrids penselns bredd medurs (0° till 180°).',
'Knappen är bara aktiverad när den valda penseln är parametrisk. Då dupliceras penseln och penselredigeraren öppnas så att du kan ändra kopian. Den sparas automatiskt i din personliga <link linkend="gimp-prefs-folders-data">penselmapp</link>.',
'Med den här knappen kan du ta bort alla fel i loggen.',
'Med den här knappen kan du spara felloggen i en fil. I en dialogruta väljer du namn på loggfilen och målmapp. Mer information om att spara filer finns i <xref linkend="gimp-save-dialog"/>.'
]
assert len(keys)==len(translations)==20
potsha=hashlib.sha256((B/'latest.pot').read_bytes()).hexdigest();assert potsha=='b0815a6cd893372f231d093d843cf55e5c224e708c4e7ccf73ef4b5a25d6b55f'
latest=polib.pofile(str(B/'latest.sv.po'));origmap={e.msgid:e for e in latest if e.msgid and not e.obsolete};workpath=R/'reviews/gnome-progress/current/gimp-help.master.dialogs.work.sv.normalized.po';work=polib.pofile(str(workpath));wm={e.msgid:e for e in work if e.msgid and not e.obsolete}
original=polib.POFile();original.metadata=latest.metadata.copy();rev=polib.POFile();rev.metadata=latest.metadata.copy()
for s,t in zip(keys,translations):
 o=origmap[s];original.append(o);rev.append(polib.POEntry(msgid=s,msgstr=t,occurrences=o.occurrences,comment=o.comment,tcomment=o.tcomment,flags=[f for f in o.flags if f!='fuzzy'],previous_msgid=o.previous_msgid));wm[s].msgstr=t
 if 'fuzzy' in wm[s].flags:wm[s].flags.remove('fuzzy')
original.save(str(B/'original.po'));rev.save(str(B/'reviewed.po'));work.save(str(workpath));work.save(str(R/'reviews/gnome-progress/current/gimp-help.master.dialogs.work.sv.po'))
(B/'keys.txt').write_text('\n'.join(keys)+'\n');(B/'reviewed-text.txt').write_text('\n'.join(translations)+'\n');(B/'source-files.txt').write_text('\n'.join(sorted({origmap[s].occurrences[0][0].split(':')[0] for s in keys}))+'\n');(B/'reviewed.diff').write_text(''.join(difflib.unified_diff((B/'original.po').read_text().splitlines(True),(B/'reviewed.po').read_text().splitlines(True),fromfile='latest.sv.po (selected 20)',tofile='reviewed.po (batch 228)')))
(B/'fetch-info.json').write_text(json.dumps({'pot_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.pot','pot_sha256':potsha,'po_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.sv.po','po_sha256':hashlib.sha256((B/'latest.sv.po').read_bytes()).hexdigest(),'activity_url':'https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/','activity_sha256':hashlib.sha256((B/'activity.html').read_bytes()).hexdigest(),'activity_stats':{'translated':271,'fuzzy':834,'untranslated':2302,'total':3407},'upstream_commit':json.loads((B/'upstream-branch.json').read_text())['sha']},ensure_ascii=False,indent=2)+'\n')
# Refresh exact TM source entries after review, including existing variants.
tmxfile=R/'sv-gnome.tmx';tree=ET.parse(tmxfile);root=tree.getroot();seen=0;upd=0
for tu in root.findall('.//tu'):
 vals={x.get('{http://www.w3.org/XML/1998/namespace}lang'):x for x in tu.findall('tuv')}
 if 'en' in vals and 'sv' in vals:
  s=''.join(vals['en'].find('seg').itertext())
  if s in keys:
   seen+=1;seg=vals['sv'].find('seg');dst=translations[keys.index(s)]
   if ''.join(seg.itertext())!=dst:seg.text=dst;upd+=1
tree.write(tmxfile,encoding='utf-8',xml_declaration=True)
tm=polib.pofile(str(R/'sv-gnome.po'));pu=0
for e in tm:
 if e.msgid in keys and e.msgstr!=translations[keys.index(e.msgid)]:e.msgstr=translations[keys.index(e.msgid)];pu+=1
tm.save(str(R/'sv-gnome.po'))
(B/'tm-counts.json').write_text(json.dumps({'exact_source_unit_hits':seen,'reviewed_source_pairs':20,'suggestions_verified':20,'tmx_pairs_updated':upd,'po_entries_updated':pu},ensure_ascii=False,indent=2)+'\n')
assert seen>=20
print(json.dumps({'entries':20,'TM_units':seen,'TMX_updated':upd,'TM_PO_updated':pu},ensure_ascii=False))
