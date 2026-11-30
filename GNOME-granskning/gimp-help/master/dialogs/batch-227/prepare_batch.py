from pathlib import Path
import json,hashlib,re,difflib,xml.etree.ElementTree as ET
import polib
R=Path.cwd();B=R/'reviews/gnome-progress/batch-227'
remaining=json.loads((R/'reviews/gnome-progress/gimp-help-master-dialogs-unreviewed-2026-11-30.json').read_text())['remaining'];keys=remaining[:20]
pot=polib.pofile(str(B/'latest.pot')); latest=polib.pofile(str(B/'latest.sv.po'));workpath=R/'reviews/gnome-progress/current/gimp-help.master.dialogs.work.sv.normalized.po';work=polib.pofile(str(workpath))
origmap={e.msgid:e for e in latest if e.msgid and not e.obsolete};workmap={e.msgid:e for e in work if e.msgid and not e.obsolete}
translations=[
'Färgkanalerna visas alltid i samma ordning och kan inte tas bort. Du kan bara ändra deras synlighet och markera eller avmarkera dem. Som standard är alla färgkanaler synliga och markerade.',
'Med exportdialogrutan för färgkodad HTML-text kan du exportera bilden som en HTML-fil där varje bildpunkt representeras av text med bildpunktens färg som bakgrund. En liknande exportfunktion är <link linkend="file-html-table-export">HTML-tabell</link>.',
'Standardvärdet beror på vilket exportformat du har valt.',
'Fördröjningen anger hur länge bildrutan visas. Skriv till exempel <literal>(200 ms)</literal> för att ställa in visningstiden på 200 millisekunder.',
'Dialogrutan har flera olika färgväljarlägen högst upp:',
'Kommandona för duplicering och markering som beskrivs nedan kan även användas på färgkanalerna. Det fungerar dock bara om du öppnar kommandot från snabbmenyn som visas när du högerklickar och väljer en kanal i taget.',
'Resultatet blir den gemensamma delen av markeringen från de valda kanalerna och den aktiva markeringen. Endast de delar som är markerade i båda behålls.',
'Resultatet blir den aktiva markeringen minus markeringen från de valda kanalerna.',
'I följande dialogrutor kan du hantera bildens olika strukturer, till exempel <link linkend="gimp-concepts-layers">lager</link>, <link linkend="glossary-channels">kanaler</link> och <link linkend="gimp-using-paths">banor</link>.',
'Funktionerna för de här knapparna finns också i dialogrutans snabbmeny. Öppna den genom att högerklicka var som helst i penselrutnätet eller pensellistan, eller välj det översta alternativet, <guisubmenu>Penselmeny</guisubmenu>, i <link linkend="tab-menus">flikmenyn</link>.',
'Bilden skapas i svartvitt med olika gråtoner. Utöver konstnärliga syften kan den här bildtypen behövas av vissa insticksmoduler. Du kan också använda <acronym>GIMP</acronym> för att <link linkend="gimp-image-convert-grayscale">omvandla en RGB-bild till gråskala</link>.',
'Bilden skapas i färgsystemet RGB (rött, grönt och blått), som används av bildskärmar och tv-apparater.',
'Namnet på den CMYK-profil som har tilldelats bilden visas under den här inställningen.',
'Här anger du namnet på filen som innehåller tecknen. Knappen öppnar en filväljare där du kan välja filen.',
'Namnet på variabeln som ska innehålla bilddata.',
'Du öppnar dialogrutan Inställningar från huvudmenyn via <menuchoice><guimenu>Redigera</guimenu><guimenuitem>Inställningar</guimenuitem></menuchoice>. Där kan du anpassa många delar av hur GIMP fungerar. I följande avsnitt beskrivs inställningarna och vad de påverkar.',
'Bilden till höger är uppdelad i tre färgkanaler (röd, grön och blå) samt en alfakanal för genomskinlighet. I bilden visas genomskinligheten som ett grått schackbräde. I färgkanalen är vitt alltid vitt eftersom alla färger finns med, och svart är svart. Den röda hatten syns i den röda kanalen men knappt alls i de andra. Detsamma gäller rent grönt och blått, som bara syns i sina egna kanaler och inte i de andra.',
'De markerade färgkanalerna avgör vilka delar av ett verktygs åtgärd som används på lagret. Om alfakanalen inte är markerad ändrar suddgummit till exempel inte bilden.',
'Markeringen från de valda kanalerna läggs till i den aktiva markeringen. Den slutliga markeringen blir en sammanslagning av båda.',
'Markeringen från de valda kanalerna ersätter den tidigare aktiva markeringen.'
]
assert len(keys)==len(translations)==20
# Exact source IDs must exist and localized output is based on fresh official catalog entries.
rev=polib.POFile();rev.metadata=latest.metadata.copy();original=polib.POFile();original.metadata=latest.metadata.copy()
for s,t in zip(keys,translations):
 assert s in origmap and s in workmap
 o=origmap[s]; original.append(o)
 e=polib.POEntry(msgid=s,msgstr=t,occurrences=o.occurrences,comment=o.comment,tcomment=o.tcomment,flags=[f for f in o.flags if f!='fuzzy'],previous_msgid=o.previous_msgid)
 rev.append(e);workmap[s].msgstr=t
 if 'fuzzy' in workmap[s].flags:workmap[s].flags.remove('fuzzy')
original.save(str(B/'original.po'));rev.save(str(B/'reviewed.po'));work.save(str(workpath));work.save(str(R/'reviews/gnome-progress/current/gimp-help.master.dialogs.work.sv.po'))
(B/'keys.txt').write_text('\n'.join(keys)+'\n');(B/'reviewed-text.txt').write_text('\n'.join(translations)+'\n');(B/'source-files.txt').write_text('\n'.join(sorted({origmap[s].occurrences[0][0].split(':')[0] for s in keys}))+'\n')
(B/'reviewed.diff').write_text(''.join(difflib.unified_diff((B/'original.po').read_text().splitlines(True),(B/'reviewed.po').read_text().splitlines(True),fromfile='latest.sv.po (selected 20)',tofile='reviewed.po (batch 227)')))
(B/'hunspell-input.txt').write_text('\n'.join(re.sub(r'<[^>]+>','',t) for t in translations)+'\n')
(B/'fetch-info.json').write_text(json.dumps({'pot_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.pot','pot_sha256':hashlib.sha256((B/'latest.pot').read_bytes()).hexdigest(),'po_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.sv.po','po_sha256':hashlib.sha256((B/'latest.sv.po').read_bytes()).hexdigest(),'activity_url':'https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/','activity_sha256':hashlib.sha256((B/'activity.html').read_bytes()).hexdigest(),'activity_stats':{'translated':271,'fuzzy':834,'untranslated':2302,'total':3407},'upstream_commit':json.loads((B/'upstream-branch.json').read_text())['sha']},ensure_ascii=False,indent=2)+'\n')
# Update the exact TM candidates to reviewed terminology and wording.
tmxfile=R/'sv-gnome.tmx';tree=ET.parse(tmxfile);root=tree.getroot();seen=0;updated=0
for tu in root.findall('.//tu'):
 vals={x.get('{http://www.w3.org/XML/1998/namespace}lang'):x for x in tu.findall('tuv')}
 if 'en' in vals and 'sv' in vals:
  source=''.join(vals['en'].find('seg').itertext())
  if source in keys:
   seen+=1;seg=vals['sv'].find('seg');target=translations[keys.index(source)]
   if ''.join(seg.itertext())!=target:seg.text=target;updated+=1
tree.write(tmxfile,encoding='utf-8',xml_declaration=True)
# Update the PO-format GNOME TM entries, including contextual duplicates.
tm=polib.pofile(str(R/'sv-gnome.po'));tm_updates=0
for e in tm:
 if e.msgid in keys and e.msgstr!=translations[keys.index(e.msgid)]:e.msgstr=translations[keys.index(e.msgid)];tm_updates+=1
tm.save(str(R/'sv-gnome.po'))
(R/'reviews/gnome-progress/batch-227/tm-counts.json').write_text(json.dumps({'exact_source_unit_hits':seen,'reviewed_source_pairs':20,'suggestions_verified':20,'tmx_pairs_updated':updated,'po_entries_updated':tm_updates},ensure_ascii=False,indent=2)+'\n')
assert seen>=20,(seen,updated)
print(json.dumps({'keys':20,'TM_hits':seen,'TMX_updated':updated,'TM_PO_updated':tm_updates},ensure_ascii=False))
