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
EXPECTED_SOURCE = {'libvirt-daemon-driver-vbox': '34b4050f94f88940fa5bb863eb3148616a9d88a368d7588267730250424f132a', 'munin-plugins-core': '8680c8d2e292dc2d089937dcd7ce5e683503f685e8a985b7741ccd4e8aee8c38', 'firefox-esr-l10n-es-ar': '599e23cd9736495d9cc22cdd86cf5b0c5dbbc6372d8960f9349daa80865556a0', 'firefox-esr-l10n-es-cl': 'c37e25cace12191e6d195b70bcd47d4256125fbcea37b6a71c7341888028476c', 'firefox-esr-l10n-en-gb': 'e398d2bdab80a50ca380737e50c2437c550e92e3695fefccd84b2ef97727a90e', 'samba-dsdb-modules': '4f2975b5d5ac10b73460e7c41606aa0045146db74f1bc28fc553e27acdc1b119', 'libvirt-daemon-system': '00dd0383e8d75088c92a86caee6168be33bbbbb935dbc21b13300d10bd17b830', 'libpcre2-dev': 'b1b3930f0e94109acbbd0a7bc80e3aa3eae147808979ad71f513e79902965be8', 'libreoffice-uiconfig-draw': '263b0252cc39c61cd83ab2643037140f863b618ba0b0468a3b92575b2b50852e', 'libvirt-daemon-config-network': 'b2c6cf293b69a5bbb359e6454046a5f597715712631ec322868b1331f3310a91', 'libvirt-daemon-config-nwfilter': '402d4aa1f7fe070364f059ed960aa5b1cb8a7d4b84b7eee319d71cefd7098fcb', 'libclucene-contribs1t64': 'c4f4967ccb835d4d4acbbabf8197103b65aa9041a3c5a443cfa3188dc73faa27', 'zeitgeist-core': 'b12cf8a9b743a52e3ccaa0eaa6e7b337e4248b7717d4e5a390617313776f434f', 'criu': 'cbc6073cf6e80c5cfd098902d03496f586f95f566bebc86eacd929be6d3fa57f'}  # gitleaks:allow - public source SHA256
TEXT = {'libvirt-daemon-driver-vbox': ('Virtualiseringsdemon – anslutningsdrivrutin för VirtualBox', ['libvirt exponerar ett långsiktigt stabilt API som kan användas för att interagera med olika hypervisorer. Arkitekturen är mycket modulär och de flesta funktioner implementeras som valfria drivrutiner. Det kan användas från C och flera andra programspråk och ligger till grund för virtualiseringslösningar anpassade för en rad användningsfall.', 'Detta paket innehåller anslutningsdrivrutinen för VirtualBox.']), 'munin-plugins-core': ('Nätverksomfattande ramverk för diagram (insticksmoduler för noden)', ['Munin är en mycket flexibel och kraftfull lösning för att skapa diagram över nästan allt tänkbart i ditt nätverk, samtidigt som det är mycket enkelt att installera och konfigurera.', 'Detta paket innehåller de officiella insticksmodulerna för Munin-noden, som kan hämta vanliga värden som processoranvändning, nätverksanvändning och medelbelastning.', 'Det är mycket enkelt att skapa egna insticksmoduler som kan hämta andra systemspecifika värden och det görs ofta på några minuter. Du kan också skapa insticksmoduler som vidarebefordrar information från andra enheter i nätverket som inte kan köra Munin, till exempel en switch eller en server med ett annat operativsystem, med hjälp av SNMP eller liknande teknik.', 'Munin är skrivet i Perl och använder i stor utsträckning Tobi Oetikers utmärkta RRDtool. För att se ett verkligt exempel på Munin i bruk kan du följa en länk från <http://munin-monitoring.org/> till en aktiv installation.']), 'firefox-esr-l10n-es-ar': ('Språkpaket för spanska (Argentina) för Firefox ESR', ['Firefox ESR är en kraftfull, utbyggbar webbläsare med stöd för modern webbteknik.', 'Detta paket innehåller lokaliseringen av Firefox ESR till spanska (Argentina).']), 'firefox-esr-l10n-es-cl': ('Språkpaket för spanska (Chile) för Firefox ESR', ['Firefox ESR är en kraftfull, utbyggbar webbläsare med stöd för modern webbteknik.', 'Detta paket innehåller lokaliseringen av Firefox ESR till spanska (Chile).']), 'firefox-esr-l10n-en-gb': ('Språkpaket för engelska (Storbritannien) för Firefox ESR', ['Firefox ESR är en kraftfull, utbyggbar webbläsare med stöd för modern webbteknik.', 'Detta paket innehåller lokaliseringen av Firefox ESR till engelska (Storbritannien).']), 'samba-dsdb-modules': ('Sambas databas för katalogtjänster', ['Samba är en implementation av SMB/CIFS-protokollet för Unix-system som ger stöd för plattformsoberoende fildelning med Microsoft Windows, OS X och andra Unix-system. Samba kan också fungera som domänkontrollant eller medlemsserver i Active Directory- eller NT4-liknande domäner.', 'Detta paket innehåller LDB-insticksmoduler som lägger till stöd för olika Active Directory-funktioner i LDB-biblioteket.']), 'libvirt-daemon-system': ('Virtualiseringsdemon – vanlig QEMU-baserad installation', ['libvirt exponerar ett långsiktigt stabilt API som kan användas för att interagera med olika hypervisorer. Arkitekturen är mycket modulär och de flesta funktioner implementeras som valfria drivrutiner. Det kan användas från C och flera andra programspråk och ligger till grund för virtualiseringslösningar anpassade för en rad användningsfall.', 'Detta paket innehåller inga egna filer utan är ett bekvämt sätt att i ett steg skapa den vanligaste typen av libvirt-konfiguration (lokal QEMU-hypervisor).']), 'libpcre2-dev': ('Nytt bibliotek för Perl-kompatibla reguljära uttryck – utvecklingsfiler', ['Detta är PCRE2, den nya implementationen av PCRE, ett bibliotek med funktioner för stöd för reguljära uttryck vars syntax och semantik ligger så nära programspråket Perl 5 som möjligt. Nya projekt bör använda detta bibliotek i stället för det äldre biblioteket, som förvirrande nog kallas pcre3 i Debian.', 'Till skillnad från föregående version av PCRE ingår inget C++-bibliotek i PCRE2. Användare som vill slippa porta sin C++-kod till PCRE2:s C-API kan överväga paketet libre2-dev i Debian, som försöker tillhandahålla ett liknande C++-API som libpcrecpp i tidigare versioner av PCRE.', 'Detta paket innehåller utvecklingsfilerna, däribland huvudfiler, statiska bibliotek och dokumentation.']), 'libreoffice-uiconfig-draw': ('Gränssnittsdata (”config”) för LibreOffice Draw', ['LibreOffice är en fullfjädrad kontorssvit som i stort sett kan ersätta Microsoft(R) Office.', 'Detta paket innehåller intern ”konfiguration” av olika gränssnittskomponenter. Den är inte avsedd att redigeras. Den har bara brutits ut för andra pakets beroenden.', 'Du behöver vanligen inte installera detta paket manuellt utan det bör installeras genom andra paket.']), 'libvirt-daemon-config-network': ('Virtualiseringsdemon – konfigurationsfiler (standardnätverk)', ['libvirt exponerar ett långsiktigt stabilt API som kan användas för att interagera med olika hypervisorer. Arkitekturen är mycket modulär och de flesta funktioner implementeras som valfria drivrutiner. Det kan användas från C och flera andra programspråk och ligger till grund för virtualiseringslösningar anpassade för en rad användningsfall.', 'Detta paket innehåller konfigurationen för libvirts ”default”-nätverk.']), 'libvirt-daemon-config-nwfilter': ('Virtualiseringsdemon – konfigurationsfiler (standardnätverksfilter)', ['libvirt exponerar ett långsiktigt stabilt API som kan användas för att interagera med olika hypervisorer. Arkitekturen är mycket modulär och de flesta funktioner implementeras som valfria drivrutiner. Det kan användas från C och flera andra programspråk och ligger till grund för virtualiseringslösningar anpassade för en rad användningsfall.', 'Detta paket innehåller konfigurationen för standarduppsättningen nwfilter-filter.']), 'libclucene-contribs1t64': ('Språkspecifika textanalysatorer (körfiler)', ['CLucene är en C++-portering av den populära sökmotorn Apache Lucene (http://lucene.apache.org/java). Den ges ut under LGPL eller Apache-licensen.', 'CLucene strävar efter att vara ett snabbt alternativ till Java Lucene och dess API liknar Java-versionens. CLucene har nyligen uppdaterats till Lucene 1.4.3. Det innehåller det mesta av samma funktionalitet som Java-versionen, med undantag för Socket, Threading och de särskilda cacheändringarna.', 'Detta paket innehåller filerna som behövs för att köra program som använder CLucenes contribs-bibliotek (språkspecifika textanalysatorer för CLucene).']), 'zeitgeist-core': ('Ramverk för händelseloggning – motor', ['Zeitgeist är en tjänst som loggar användarens aktiviteter och händelser (öppnade filer, besökta webbplatser, samtal med andra personer med mera) och gör relevant information tillgänglig för andra program.', 'Det fungerar som en omfattande aktivitetslogg och gör det också möjligt att fastställa relationer mellan objekt utifrån användningsmönster.', 'Detta paket innehåller huvuddemonen (i dess nya Vala-implementation med kodnamnet ”Bluebird”). Det innehåller också FTS-tillägget (Full Text Search).']), 'criu': ('Kontrollpunkter och återställning i användarrymden', ['criu innehåller verktygen för att skapa kontrollpunkter för och återställa processer i användarrymden.', 'Det kan frysa en körande container (eller ett enskilt program) och spara dess tillstånd på disk som en kontrollpunkt. Sparade data kan användas för att återställa programmet och köra det exakt som det var vid frysningen. Med denna funktion blir bland annat direktmigrering av program eller containrar, ögonblicksbilder och fjärrfelsökning möjliga.', 'Detta paket tillhandahåller binärfilerna criu och compel, som utgör huvuddelen av criu:s funktionalitet.', 'Observera att skripten ”criu-ns” och ”crit” följer med paketet python3-pycriu.'])}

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
