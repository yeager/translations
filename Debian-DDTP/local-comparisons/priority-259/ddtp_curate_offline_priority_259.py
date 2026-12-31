#!/usr/bin/env python3
"""Correct eleven source-compared drafts, then run all local QA tools."""
import hashlib
import json
import subprocess
import sys
import textwrap
import time
from ddtp_offline_review import ROOT, SPOOL, connect
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

# Exact source revisions and source-compared translations.
EXPECTED_SOURCE = {'s-nail': '0802397e2ae298140749de7063281643f7e0f906093f346b352847a8868f90d4', 'libavformat-dev': 'e601e2c8f38010e8e8d9d635124609c37081c27c1c03d5fb584e43c5d273bbaf', 'libhfsp0t64': 'e60c882351889a06123e0257f35fa5296599f34308dc9037dad308207387594e', 'asterisk-moh-opsound-wav': 'c5e5f82683c17caf211f24ca8d02ec7926fce6c709a9a73ba73f5a29e94b9055', 'etc1tool': '7ca674b94aaa273a794bcba8fea3edb9ff41831bda3f07f7eb2d085bbb76bac4', 'untex': '6cd5fa8c258a8f0ae3b92cd53b32044bfcfbf45e21e8d0e64520c6778e48884e', 'libzbar0t64': 'a141441c059f2339396ae651ef5117c656aeacf22b1fecfbb68a7c468cbc54d5', 'libjs-inherits': '92d5decd32a968f6b874e144afc1f0913c1fa8f994baf920817e1d0db61b59e1', 'python3-all': '212329813cc1094f22994d06d99e70dab28aad7f5e16d4b3dc54dcb50b22e67c', 'python3-inflate64': 'f32f869aa7a03c70cc716371b45a4bd09eff11f4f43fa5e3642e53bee1e8555b', 'dmtracedump': 'c26eb95afd8b5f3670ff1861573b554b3c9ec687c3bf780cca8a08477ffad06c', 'iswiss': '42ee6dba9e0184a6130989cd22bdc6b5fa79a5174aface4be0577fe6a068b4ef', 'numactl': '2e8a65df2981bef3a7b921884918dece8fce2b08900f63616c63f5f7e29eb736', 'python3-gast': '8ece975ce7fec6da5e0834714aa7deb4a9a4cd448f4e2b9e03608063aadfbe51', 'hitori': '3ba036221ac247bfd6b117b6c01b962faebf462972414f81c8a9aeab988cf4d2', 'libuim8': '0c4a6e0230c8facc8a8091810bee144ac6f68d1b4fd13bb808eb9e4d4ad4dc5d', 'libstring-escape-perl': '6a107ce2fba5c0b8a5c36a9541e5cb81d29342d1575786b968a3b0836d8875f0', 'junit4': 'b19244447ab2822078b353f5b8b487c78d63d97ba820f9c059e240ed314cf6bb'}  # gitleaks:allow (public source SHA-256 hashes)
TEXT = {'s-nail': ['Funktionsrikt BSD-verktyg för e-post (mail(1))', ['S-nail är ett system för e-posthantering med en kommandosyntax som påminner om ed(1), där raderna har ersatts av meddelanden. Det är avsett att tillhandahålla funktionerna i POSIX-kommandot mailx(1) och erbjuder mestadels valfria tillägg för radredigering, IDNA, MIME, S/MIME, SMTP och POP3 (samt IMAP). Det kan användas som språk för satsvis e-posthantering. S-nail härstammar från Heirloom mailx, tidigare kallat nail, som i sin tur bygger på Berkeley Mail med anor från 1970-talet.']], 'libavformat-dev': ['FFmpeg-bibliotek med muxare och demuxare för mediebehållare – utvecklingsfiler', ['FFmpeg är ett ledande multimedieramverk som kan avkoda, koda, omkoda, multiplexera, demultiplexera, strömma, filtrera och spela upp nästan allt som människor och maskiner har skapat. Det stöder såväl de mest obskyra gamla formaten som de allra nyaste.', 'Detta bibliotek tillhandahåller ett generellt ramverk för multiplexering och demultiplexering av ljud-, video- och undertextströmmar. Det omfattar flera muxare och demuxare för olika mediebehållarformat. Det stöder också flera in- och utmatningsprotokoll för åtkomst till medieresurser.', 'Detta paket innehåller utvecklingsfilerna.']], 'libhfsp0t64': ['Delat bibliotek för åtkomst till HFS+-formaterade volymer', ['HFS+ är en moderniserad version av Apple Computers filsystem HFS. Det används numera flitigt i nyare versioner av Mac OS. hfsplus består av ett bibliotek och en uppsättning verktyg som ger åtkomst till HFS+-volymer.', 'Detta paket innehåller en delad version av biblioteket.']], 'asterisk-moh-opsound-wav': ['Extra ljudfiler för Asterisk – engelska/WAV', ['Asterisk är en verktygslåda med öppen källkod för telefonväxlar och telefoni. Det fungerar på sätt och vis som mellanvara mellan internet- och telefonikanaler på den underliggande nivån och internet- och telefoniapplikationer på den överliggande nivån.', 'Asterisk innehåller en uppsättning standardljudfiler i olika format. Detta paket innehåller flera musikfiler för telefonköer i WAV-format (8 kHz, mono).']], 'etc1tool': ['Konverteringsverktyg för ETC1', ['etc1tool är ett kommandoradsverktyg som låter dig koda PNG-bilder till komprimeringsstandarden ETC1 och avkoda ETC1-komprimerade bilder till PNG igen. Det ingår i Android SDK för arbete med mediefiler för spelappar. Standarden för texturformatet ETC1 finns här:\nhttp://www.khronos.org/registry/gles/extensions/OES/OES_compressed_ETC1_RGB8_texture.txt']], 'untex': ['Ta bort LaTeX-kommandon från indata', ['Programmet tar bort ”vissa LaTeX-kommandon” från en fil och försöker vid behov även ta bort all matematik. Det har också ett alternativ för att följa kommandona \\input och \\include i filen. Indata läses från filer och resultaten skickas till standardutdata.']], 'libzbar0t64': ['Avläsare och avkodare för QR-koder och streckkoder (bibliotek)', ['ZBar är ett bibliotek för att läsa av och avkoda streckkoder från olika källor såsom videoströmmar, bildfiler eller råa intensitetssensorer. Det stöder EAN-13/UPC-A, UPC-E, EAN-8, Code 128, Code 39, Interleaved 2 of 5 och QR Code.', 'Detta paket innehåller biblioteket.']], 'libjs-inherits': ['Webbläsarbibliotek som tillhandahåller inherits-funktionen från Node.js', ['node-inherits tillhandahåller standardimplementationen av inherits från Node.js-modulen util och gör det möjligt för paketerare som browserify att utelämna hela util-paketet i klientkoden.', 'Modulen rekommenderas för all kod som endast behöver funktionen inherits och som kan komma att köras även i en webbläsare.', 'Detta är webbläsarmodulen.']], 'python3-all': ['Paket som är beroende av alla Python 3-körmiljöversioner som stöds', ['Paketet är för närvarande beroende av python3.14 och python3.15.', 'Detta är ett beroendepaket som används som byggberoende av andra paket för att undvika hårdkodade beroenden av specifika Python 3-körmiljöer.']], 'python3-inflate64': ['Utökad Deflate-komprimeringsalgoritm', ['inflate64 är ett Python-paket som tillhandahåller klasserna ”Deflater” och ”Inflater” för att komprimera och dekomprimera med den utökade Deflate-algoritmen.']], 'dmtracedump': ['Skapar grafiska anropsstackdiagram från Android-spårningsloggar', ['dmtracedump återger anropsstackdata som ett träddiagram där varje nod representerar ett metodanrop. Det visar anropsflödet från överordnade till underordnade noder med hjälp av pilar.']], 'iswiss': ['Ordbok med schweizisk tysk stavning för ispell', ['Detta är en ordbok för ispell med den nya tyska stavningen (de-CH-1996), som används sedan 1998-08-01 och är obligatorisk sedan 2005-08-01.', 'Den bygger på den välkända ordboken hkgerman med den gamla tyska stavningen, som finns som iogerman, med många rättelser och tillägg.', 'Denna variant stöder schweizisk stavning. Det omfattar vissa schweiziska ord och användning av ss i stället för den tyska sz-ligaturen.']], 'numactl': ['Verktyg för NUMA-schemaläggning och minnesplacering', ['numactl kör processer med en viss policy för NUMA-schemaläggning (Non-Uniform Memory Architecture) eller minnesplacering. Det kan dessutom ange en beständig policy för delade minnessegment eller filer.']], 'python3-gast': ['Kompatibilitetslager för syntaxträd i olika Python-versioner (Python 3)', ['Tillhandahåller ett enhetligt API för abstrakta syntaxträd i olika Python-versioner, däribland Python 2 och Python 3. API:et är i sin tur kompatibelt med API:et i standardbibliotekets ”ast”-modul.', 'Detta paket innehåller Python 3-versionen av biblioteket.']], 'hitori': ['Logikpusselspel som liknar sudoku', ['Hitori-pussel ger dig ett rutnät fyllt med tal. Målet är att ta bort tal så att ingen rad eller kolumn innehåller dubbletter.', 'Denna implementation stöder ångra och gör om, kan ge ledtrådar och skapar pussel med upp till 10 × 10 rutor.']], 'libuim8': ['Universal Input Method – uim-bibliotek', ['Uim är ett bibliotek med moduler för inmatningsmetoder som stöder olika skriftsystem och kan fungera som gränssnitt för en rad inmatningsmetoder, däribland Anthy, Canna och SKK för japanska, Pinyin för kinesiska, Byeoru för koreanska och M17n för många andra språk. De flesta funktionerna är implementerade i Scheme, vilket gör det mycket enkelt och flexibelt.', 'Detta paket innehåller de delade biblioteken för uim.']], 'libstring-escape-perl': ['Modul för hantering av strängar med escape-sekvenser', ['String::Escape är en Perl-modul som tillhandahåller ett flexibelt anropsgränssnitt till användbara strängkonverteringsfunktioner. Dessa omfattar att tillämpa och expandera standardiserade omvända snedstreckssekvenser i C-/Unix-stil såsom \\n och \\t, omge med och ta bort dubbla citattecken samt trunkera till önskad längd.']], 'junit4': ['Ramverk för regressionstestning i Java', ['JUnit är ett enkelt ramverk för att skriva upprepningsbara tester. Det är en instans av xUnit-arkitekturen för enhetstestramverk.', 'JUnit 4 använder Java 5-funktioner såsom generiska typer och annoteringar. Om du behöver kompatibilitet med tidigare Java-versioner bör du i stället använda paketet junit (version 3).']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check','qa_pending') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
  if not row:
   continue
  source, old, raw, rank, release = row
  item = json.loads(raw)
  if sha(item['original_short'],item['original_long']) != source or candidate_sha(item) != old:
   raise ValueError('Revision mismatch: '+name)
  long = '\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in paras)
  revised = dict(item,candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=False,advisory_only=True)
  validate(revised)
  if structure_issues(item['original_long'],long) or issues(revised):
   raise ValueError('Language gate: '+name+' '+str(issues(revised)))
  selected.append((name,source,old,revised,rank,release))
 if not selected:
  return
 rows=[r[3] for r in selected]
 token=hashlib.sha256(json.dumps(rows,sort_keys=True,ensure_ascii=False).encode()).hexdigest()[:20]
 batch=SPOOL/('batch-'+token+'.json')
 if not batch.exists():
  batch.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(batch)],check=True,cwd=ROOT,timeout=900)
 report=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
 assert report['batch_sha256']==hashlib.sha256(batch.read_bytes()).hexdigest()
 checks={r['package']:r for r in report['rows']}
 with db:
  for name,source,old,item,rank,release in selected:
   q=checks[name]; new=candidate_sha(item)
   if not q['all_five_reports_current'] or q['lint_errors'] or q['candidate_sha256']!=new or q['source_sha256']!=source:
    print(name,'QA rejected',flush=True)
    continue
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
