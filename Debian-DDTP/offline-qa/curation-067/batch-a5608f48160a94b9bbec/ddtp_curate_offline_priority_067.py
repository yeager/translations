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

# Exact source revisions used for this curated batch.
EXPECTED_SOURCE = {'libkf5kiontlm5': 'c4e1b9e4e84ab58a399f7f571922e881fbd468bd910803e46fb974783a354251', 'libfakeroot': '8f091426b0f5a9a89dab8bc232bcd64141f483a19d5efb8b5dfc01aa1a938dc0', 'crun': 'a0aaf607d32c856f4cef6291846c4493049e02dabae6036af6e38cef64c277d3', 'default-jre-headless': 'd6409d00429e066b79c60aec6889c1206b5c2661c1d536c24de9b5479da645ad', 'fonts-vlgothic': '2558425926ec55ae1fd236293543d0cfa37f7679b797b25748c80a0c4e536a18', 'libboost-program-options1.92.0': '25e6e471cc9122ca0fab9cf34352a257bdc9517a56b8149e2e318c681e06e2a2', 'libraw25': '626a03cdf1f000313a260fff68d1e2927b48211ad0514a59e8d3b93e7654d30d', 'libboost-thread1.92.0': 'b4e65939b4c4ba00f6f79baffd7861f4be1cdd1b0de55167d495e435dfbf0ae9', 'libconfig++15': 'c363c9a551318d7d2175ab7651014defedc384f84a18559abeac5ec9d4837c02', 'ansible-core': '0bdc30a2637cf3f9583d2d28773c2b502cd7ecfa33242aa506a095fc4e5679af', 'libfmt12': '1389fe8a56f7b1e950d5878b842aa99da7b904197ac15a22b873466620024e91'}  # gitleaks:allow - public source SHA256 digests

# Exact source revisions and source-compared translations.
EXPECTED_SOURCE = {'libossp-uuid16': '55a9a951e865fe9716813934f7141dfbeaef91ef473c8794f5f99280b852cbfb', 'libspdlog1.17': 'f0069098366cdafbe11af55d981208ecbca9ea6f0a0f22b3229e59e272fd2de1', 'libhd21t64': '08aeb32a8b02b4d8821a5fa7746d34acbe4154841a7a553a812d328e54769c56', 'libiso9660-12': '3b96024607b98a89794424a4373d403045b467e15c1d768436c867c59a558fda', 'libcairo2-dev': 'bef02300723e4bbea6cd8b7a6e160413279f563d054bccea460926d0fb03c555', 'libsybdb5': 'e6a8b48293dfb32e2395450df77853cfdafed629829e2f8627a24281938f654a', 'libtiffxx6': 'd897fe5734129a8b6dca90707f1f32bb62b5d7069bf9e217cb6aef4116e418f6', 'libsuitesparseconfig7': 'd4182c290903b8e62a3c5fc6c5168b7af3e7b8dcaeccbe640d96ed2b1c06f6f5', 'libevdocument3-4t64': '01b471c7f866f1afdaef3441e4fcc0ad4bc8ed026231d72a83b9c8590bfedb8e', 'libevview3-3t64': '3b64b18481eee5d44eaca847ee119c54ee3585840feb73cccad857a29c4ec4cb', 'librubberband3': '37b2f41ce4baad25c675f0ae8fbc88f98013f215b2110d9697e263c74d5327e2', 'libmodule-pluggable-perl': '792be02753aa224f4b8a42366e3238ef5826d4da2cd69cfa6f721c463c7ef5b1'}  # gitleaks:allow - public source SHA256
TEXT = {'libossp-uuid16': ('OSSP uuid för ISO-C och C++ – delat bibliotek', ['OSSP uuid är ett C-API och ett motsvarande kommandoradsprogram för att skapa och analysera universellt unika identifierare (UUID) enligt DCE 1.1 och IETF RFC 9562. Det stöder UUID av variant 1 och följande versioner: 1 (tid och nod), 3 (namn (namnrymd+data), MD5), 4 (slumpmässig), 5 (namn (namnrymd+data), SHA-1), 6 (tid och nod med förbättrad lokalitet), 7 (UNIX-tid, slumpdata). Ytterligare API-bindningar finns för C++98 (föråldrat) och Perl 5. Valfri bakåtkompatibilitet finns för ISO-C DCE-1.1- och Perl Data::UUID-API:erna.', 'UUID är 128-bitars tal som med stor sannolikhet är unika över tid och rum och är beräkningsmässigt svåra att gissa. De är globalt unika identifierare som kan skapas lokalt utan kontakt med en global registreringsmyndighet. UUID är avsedda både för att märka stora mängder kortlivade objekt och för att tillförlitligt identifiera långlivade objekt över ett nätverk.', 'Detta paket innehåller det delade biblioteket.']), 'libspdlog1.17': ('Mycket snabbt loggningsbibliotek för C++', ['Egenskaper: Mycket snabbt, med prestanda som främsta mål. Endast huvudfiler, inga beroenden, kopiera och använd. Stöder anropsstil med cppformat och ostream. Valfritt mycket snabbt asynkront läge som använder låsfria köer och andra tekniker för att nå miljontals anrop per sekund. Anpassad formatering. Enkel- och flertrådade loggare. Lätt att utöka med egna loggmål genom att implementera en enda funktion i sink-gränssnittet. Allvarlighetsbaserad filtrering med tröskelnivåer som kan ändras både vid körning och kompilering.', 'Olika loggmål:\nRotera loggfiler, dagliga loggfiler, konsolloggning, Linux syslog.', 'Detta är den kompilerade versionen av biblioteket.']), 'libhd21t64': ('Bibliotek för maskinvaruidentifiering', ['hwinfo är verktyget för maskinvaruidentifiering i SuSE Linux.', 'I Debian Edu (Skolelinux) har hwinfo gett bättre resultat än discover vid identifiering av mus, tangentbord och bildskärm.', 'hwinfo samlar information om maskinvaran som installerats i ett system. libhd innehåller bland annat information om cdrom, zip, diskettenheter, diskar och partitioner, nätverkskort, grafikkort, bildskärm, kamera, mus, ljud, PPPoE, ISDN, modem, skrivare, skanner, BIOS, processor, USB, minne och SMP.', 'Detta paket innehåller det delade biblioteket från hwinfo-paketet.']), 'libiso9660-12': ('Bibliotek för arbete med ISO9660-filsystem', ['Detta bibliotek används för att läsa och skriva ISO9660-filsystem. Dessa filsystem används främst på CD-ROM.']), 'libcairo2-dev': ('Utvecklingsfiler för grafikbiblioteket Cairo 2D', ['Cairo är ett plattformsoberoende bibliotek som erbjuder kantutjämnad vektorbaserad rendering för flera målgränssnitt.', 'Detta paket innehåller utvecklingsbiblioteken och huvudfilerna som behövs av program som ska kompileras med Cairo.']), 'libsybdb5': ('Bibliotek för anslutning till MS SQL- och Sybase SQL-servrar', ['FreeTDS är en implementation av protokollet Tabular DataStream, som används för att ansluta till MS SQL- och Sybase-servrar över TCP/IP.', 'Detta paket innehåller de delade biblioteken för Sybase DB-Lib-API:et.']), 'libtiffxx6': ('Bibliotek för Tag Image File Format (TIFF) – C++-gränssnitt', ['libtiff är ett bibliotek som stöder Tag Image File Format (TIFF), ett vanligt format för lagring av bilddata. Detta paket innehåller det delade biblioteket för de experimentella C++-gränssnitten.']), 'libsuitesparseconfig7': ('Konfigurationsrutiner för alla SuiteSparse-moduler', ['SuiteSparse är en samling bibliotek för beräkningar med glesa matriser.', 'Biblioteket SuiteSparse_config tillhandahåller konfigurationsrutiner som är gemensamma för alla SuiteSparse-bibliotek.']), 'libevdocument3-4t64': ('Bibliotek för rendering av dokument (PostScript, PDF)', ['Detta paket innehåller libevdocument, som utför dokumentrenderingen.', 'Det levereras med bakändar för PS, PDF, DVI, TIFF, DjVu, serier och XPS.']), 'libevview3-3t64': ('Bibliotek för rendering av dokument (PostScript, PDF) – Gtk+-widgetar', ['Detta paket innehåller libevview, som tillhandahåller GTK+-widgetar för att visa dokument.']), 'librubberband3': ('Ljudbibliotek för tidssträckning och tonhöjdsförskjutning', ['Rubber Band är ett bibliotek och ett verktygsprogram som låter dig ändra tempot och tonhöjden i en ljudinspelning oberoende av varandra.']), 'libmodule-pluggable-perl': ('Modul som ger moduler stöd för insticksmoduler', ['Module::Pluggable ger ett enkelt men förhoppningsvis utbyggbart sätt att ha insticksmoduler för din modul. I huvudsak exporterar det en metod till din namnrymd som söker igenom en sökväg efter .pm-filer och omvandlar dem till klassnamn. Det kan också skapa instanser av dessa klasser.'])}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','assistant_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
  if not row:
   continue
  source, old, raw, rank, release = row
  item = json.loads(raw)
  if sha(item['original_short'],item['original_long']) != source or candidate_sha(item) != old:
   raise ValueError('Revision mismatch: '+name)
  long = '\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in paras)
  if name == 'kde-config-screenlocker':
   parts = long.split('\n .\n')
   parts[3] = (' Information om PAM finns på dess webbplats\n'
               '       http://www.kernel.org/pub/linux/libs/pam/\n'
               ' Trots webbadressen är informationen inte specifik för Linux.')
   long = '\n .\n'.join(parts)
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
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','assistant_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT OR IGNORE INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?)",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
