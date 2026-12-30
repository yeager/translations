#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 327."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-327.json'
SOURCE_HASH='a60c2ebe613a11b081e2f255cf4e8416c809c1f256113f837e66b8e8823bfc86'
REVIEW={'evolution-plugin-spamassassin': ('Standardinsticksmoduler för Evolution (SpamAssassin)', ['Evolution är en grupprogramsvit som integrerar e-post, kalender, adressbok, uppgiftslista och memo-verktyg.', 'Detta paket innehåller SpamAssassin-modulen för skräppostfiltrering i Evolution.'], 'Compared groupware and spam filter module.'), 'xfce4-verve-plugin': ('Verve-insticksmodul (kommandorad) för Xfce-panelen', ['Verve är en kommandoradsinsticksmodul för Xfce-panelen med automatisk komplettering och kommandohistorik.'], 'Compared panel plugin features.'), 'base58': ('Kommandoradsverktyg för kodning och avkodning av Base58', ['Detta paket innehåller kommandot base58, som kan användas för att koda, avkoda eller kontrollera data i en form som är kompatibel med den som Bitcoin-nätverket använder.', 'Base58 är en grupp kodningsscheman från binärt till text som används för att representera stora heltal som alfanumerisk text. Jämfört med Base64 utelämnas bokstäver som liknar varandra.'], 'Compared encoding functions and alphabet.'), 'libadwaitaqt1': ('Qt 5-portering av GNOME:s Adwaita-tema – publikt bibliotek', ['Adwaita-Qt tillhandahåller en portering till Qt 5 av Adwaita-temat, som är standardstilen i GNOME.', 'Detta paket innehåller det publika biblioteket för Adwaita-Qt som tillhandahåller Adwaita-specifika färger.'], 'Compared theme port and color library.'), 'libglibmm-2.4-dev': ('C++-omslag för GLib-verktygslådan (utvecklingsfiler)', ['GLib är ett generellt lågnivåbibliotek som främst används av GTK+/GNOME-program men är användbart även för andra program. glibmm är C++-omslaget för GLib.', 'Detta paket innehåller utvecklingsfiler.'], 'Compared GLib and glibmm roles.'), 'libktorrent6-6abi1': ('KTorrent-bibliotek för C++/Qt/KDE Frameworks', ['KTorrent-biblioteket är en implementation av BitTorrent-protokollet, främst klientsidan, baserad på C++/Qt/KDE Frameworks.', 'Biblioteket stöder anslutning till HTTP- och UDP-trackers, mainline DHT och den nya generationens Micro Transport Protocol (uTP). Det tillhandahåller dessutom många funktioner för BitTorrent-nätverk, bland annat hämtning och delning av torrentfiler, skapande av torrentfiler och verifiering av hämtade data, magnetlänkar, avancerad nodhantering och IP-blockeringslistor.'], 'Compared protocol support and features.'), 'libdb-dev': ('Berkeley Database Libraries (utveckling)', ['Detta tomma paket är beroende av det rekommenderade utvecklingspaketet som innehåller huvudfiler och statiska bibliotek för Berkeley-databasbiblioteket.'], 'Compared dependency package contents.'), 'libreoffice-l10n-hr': ('Kontorspaket – språkpaket för kroatiska', ['LibreOffice är ett fullständigt kontorspaket som tillhandahåller en nästan direkt ersättning för Microsoft(R) Office.', 'Detta paket innehåller lokaliseringen av LibreOffice till kroatiska. Det innehåller användargränssnittet, mallarna och funktionerna för autotext. (Observera att inte allt detta finns för alla språk.) Du kan byta språk för användargränssnittet med hjälp av lokalsystemet.', 'Stavningsordlistor, avstavningsmönster, synonymordböcker och hjälp ingår inte i detta paket. Några finns i separata paket (myspell-*, hyphen-*, mythes-*, libreoffice-help-*).', 'Om du bara vill kunna kontrollera stavningen med mera på andra språk kan du installera extra ordlistor, avstavningsmönster och synonymordböcker oberoende av språkpaketen.'], 'Compared Croatian locale and excluded resources.'), 'libsnappy-dev': ('Snabbt bibliotek för komprimering och dekomprimering (utvecklingsfiler)', ['Snappy är ett bibliotek för komprimering och dekomprimering. Det strävar efter mycket höga hastigheter och rimlig komprimering. Målet är inte maximal komprimering eller kompatibilitet med något annat komprimeringsbibliotek.', 'Jämfört med zlibs snabbaste läge är Snappy exempelvis en storleksordning snabbare för de flesta indata, men de resulterande komprimerade filerna är mellan 20% och 100% större. På en enda kärna i en Core i7-processor i 64-bitarsläge komprimerar Snappy med ungefär 250 MB/sek eller mer och dekomprimerar med ungefär 500 MB/sek eller mer.', 'Detta paket innehåller de utvecklingsfiler som behövs för att bygga program mot Snappy.'], 'Compared speed, percentages and development files.'), 'libvalacodegen-0.56-0': ('Internt paket för ett C#-liknande språk för GObject-systemet', ['Vala är ett nytt programmeringsspråk som syftar till att ge GNOME-utvecklare moderna språkfunktioner utan ytterligare körningskrav och utan att använda ett annat ABI än program och bibliotek skrivna i C.', 'Detta paket innehåller det delade biblioteket libvalacodegen. Det bör normalt inte användas direkt.'], 'Compared Vala ABI and internal library.'), 'libxml-security-c30': ('C++-bibliotek för digitala XML-signaturer (körningstid)', ['XML Security för C++ är ett bibliotek för specifikationen XML Digital Security.', 'Detta bibliotek har lagts ned hos Apache och underhålls nu enbart av Shibboleth-projektet för dess eget bruk. Även om licensen fritt tillåter andra projekt att använda det avråder Shibboleth-projektet från sådan användning och ger inget stöd för den.', 'Detta paket innehåller de filer som behövs för att köra program som använder biblioteket XML Security för C++.'], 'Compared maintenance caveat and runtime files.'), 'librgw2': ('Klientbibliotek för RADOS Gateway', ['RADOS är ett distribuerat objektlager som används av det distribuerade lagringssystemet Ceph. Detta paket tillhandahåller en REST-gateway till objektlagret som syftar till att implementera en övermängd av Amazons S3-tjänst.', 'Detta paket innehåller endast gränssnittet för biblioteket och huvudfilerna.'], 'Compared Ceph, S3 and interface files.')}

def main():
 if hashlib.sha256(SOURCE.read_bytes()).hexdigest()!=SOURCE_HASH:
  raise ValueError('Reviewed snapshot changed')
 with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  staged={r['package'] for r in json.loads((ROOT/'DDTP-separate-language-reviews.json').read_text())}
  jobs=[]
  for raw in json.loads(SOURCE.read_text()):
   name=raw['package']
   if name not in REVIEW or name in staged:continue
   short,paragraphs,note=REVIEW[name]
   row=draft(dict(raw,local_short=short,local_paragraphs=paragraphs))
   if not row:
    print(name,'held by draft checks',flush=True)
    continue
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
      item=row,status='compared',protocol='local-assistant-source-v1',
      manual_note='Assistentens direkta källjämförelse. '+note,
      compared_at=time.time(),timestamp=time.time())
   jobs.append((row,entry))
  if jobs:
   stage(jobs)
   for _,entry in jobs:append(entry)
  print('Source-compared candidates processed',len(jobs),flush=True)

if __name__=='__main__':main()
