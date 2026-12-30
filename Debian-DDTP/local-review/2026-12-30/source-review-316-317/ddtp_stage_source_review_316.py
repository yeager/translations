#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 316."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-316.json'
SOURCE_HASH='3f1ef314aee87e39fbf24fc625cb7444ed1e002ffcee81f49119363108c46f46'
REVIEW={'ncbi-blast+': ('Nästa generation av BLAST-verktygen för sekvenssökning', ['Basic Local Alignment Search Tool (BLAST) är det mest använda verktyget för sekvenslikhet. Det finns versioner som jämför proteinfrågor med proteindatabaser och nukleotidfrågor med nukleotiddatabaser, samt versioner som översätter nukleotidfrågor eller databaser i alla sex läsramar och jämför med proteindatabaser eller proteinfrågor. PSI-BLAST skapar en positionsspecifik poängmatris (PSSM) med en proteinfråga som utgångspunkt och använder sedan matrisen för ytterligare sökningar. Det går också att jämföra en protein- eller nukleotidfråga med en databas med PSSM:er. NCBI tillhandahåller en BLAST-webbsida på blast.ncbi.nlm.nih.gov samt en nätverkstjänst.'], 'Compared general BLAST description, names and URL.'), 'netmask': ('Hjälper till att bestämma nätmasker', ['Detta är ett litet program som är praktiskt om du ibland arbetar med brandväggar eller routrar, eventuellt som hjälpprogram i skalskript. Det kan bestämma den minsta uppsättningen nätmasker som anger ett intervall av värdar. Det kan också konvertera mellan vanliga format för IP-nätmasker och adresser.'], 'Compared general mask conversion description.'), 'remmina-plugin-exec': ('EXEC-insticksmodul för Remmina', ['Remmina är en klient för fjärrskrivbord skriven i GTK+, med målet att vara användbar för systemadministratörer och resenärer som behöver arbeta med många fjärrdatorer på både stora bildskärmar och små netbooks.', 'Remmina stöder flera nätverksprotokoll i ett integrerat och enhetligt användargränssnitt.', 'För närvarande stöds RDP, VNC, SPICE, WWW, X2Go, EXEC och SSH.', 'Detta paket innehåller EXEC-insticksmodulen för Remmina.'], 'Compared protocol list and plugin.'), 'python3-pyqt6.qtcharts': ('Python 3-bindningar för Qt6:s Charts-modul', ['Charts-modulen i PyQt6 tillhandahåller widgetar och hjälpklasser för att återge diagram i ett PyQt6-program.', 'Detta paket innehåller Python 3-versionen av modulen.'], 'Compared chart rendering and Python version.'), 'python3-pyqt6.qtwebsockets': ('Python-bindningar för Qt 6 WebSockets-modul', ['Qt WebSockets API tillhandahåller C++- och QML-gränssnitt som gör det möjligt för Qt-program att agera server som bearbetar WebSocket-förfrågningar, klient som tar emot data från servern eller båda.', 'Detta paket innehåller QtWebSockets-modulen för PyQt6.'], 'Compared server and client roles.'), 'ruby-formatador': ('Ruby-bibliotek för textformatering till STDOUT', ['Ett Ruby-bibliotek för textformatering till STDOUT som gör det enkelt att ändra färg eller indrag på den visade texten, skapa tabeller och förloppsindikatorer med mera.'], 'Compared formatting features.'), 'virtualenv': ('Skapare av virtuella Python-miljöer (beroendepaket)', ['Verktyget virtualenv skapar virtuella Python-instanser som var och en kan köras med sin egen Python-körbara fil. Varje instans kan ha olika uppsättningar moduler som kan installeras via pip. Virtuella Python-instanser kan också skapas utan root-åtkomst.', 'Detta är ett beroendepaket och kan tas bort utan problem.'], 'Compared environments and dependency package.'), 'cpp-riscv64-linux-gnu': ('GNU C-förprocessor (cpp) för riscv64-arkitekturen', ['GNU C-förprocessorn är en makroprocessor som automatiskt används av GNU C-kompilatorn för att omvandla program före själva kompileringen.', 'Detta paket har separerats från gcc för dem som behöver förprocessorn men inte korskompilatorn för riscv64-arkitekturen.', 'Detta är ett beroendepaket som tillhandahåller standardversionen av GNU C-förprocessorn för riscv64-arkitekturen.'], 'Compared preprocessor and cross-compiler distinction.'), 'dar': ('Disk ARchive: säkerhetskopiera katalogträd och filer', ['Fullfjädrat arkiveringsverktyg med stöd för differentiella säkerhetskopior, delar, komprimering och ATTR/ACL. DAR stöder också rör för fjärroperationer, bland annat med ssh.'], 'Compared archive features.'), 'yubikey-agent': ('Sömlös SSH-agent för YubiKeys', ['yubikey-agent är en lättanvänd ssh-agent för YubiKeys, skriven i Go. Nyckeln genereras på YubiKey och kan inte extraheras. Varje session kräver PIN-koden och varje inloggning en beröring. Installationen tar hand om PUK och hanteringsnyckeln.'], 'Compared key storage and authentication description.'), 'caja-xattr-tags': ('Visar utökade attribut', ['Caja är den officiella filhanteraren för skrivbordsmiljön MATE. Detta paket lägger till funktionalitet i filhanteraren Caja.', 'Tillägget Caja xattr tags gör det möjligt att visa utökade attribut för filer och mappar.'], 'Compared file manager extension.'), 'dropbear': ('Lättviktig SSH2-server och klient – startskript', ['dropbear är en SSH 2-server och klient som utformats för att vara tillräckligt liten för miljöer med lite minne och samtidigt tillräckligt funktionell och säker för allmänt bruk.', 'Den implementerar de flesta nödvändiga funktionerna i SSH 2-protokollet samt andra funktioner som vidarebefordran av autentiseringsagenter.', 'Detta paket tillhandahåller startskript för tjänstehanteraren.'], 'Compared SSH2 features and startup scripts.'), 'elpa-bazel-mode': ('Bazel-stöd för GNU Emacs', ['Detta paket tillhandahåller stöd för byggsystemet Bazel. Se https://bazel.build/ för bakgrundsinformation. Se ”manual.org” för användningsanvisningar.'], 'Compared build system and documentation URLs.')}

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
