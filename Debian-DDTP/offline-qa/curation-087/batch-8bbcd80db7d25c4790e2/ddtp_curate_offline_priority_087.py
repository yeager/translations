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
EXPECTED_SOURCE = {'libglycin-gtk4-2-0': 'ba1866fc8936f3f2aea707e1e3c5e2ed3a17f50bb6d635d2ffd5234609c6ec0c', 'python3-nltk': '17f6ae1381854acde8be47b26e4638e1eb32af31ac98f72154ff06deb93be63b', 'odbcinst': '68590105d2b3f6baba89629e914ab328e56d83b4f324ce7d1167505faf695147', 'layer-shell-qt': '67f1bcbe703c43125932f436013c798bd83bb7aecaaf865d34854ce4ccc87168', 'libfcitx5config6': '98200fae47f31cf5214a04ead4ef2fcf70a09530e4197fbd33886d53d74d5994', 'libpcp-mmv1': '8decca1e9a47f1d67e89685c3a78b7aff458669131d900b38991fc57072df9e1', 'libfcft4t64': '34e2eccba295f1c68739a4fe85b7354978f585f17bb874c9bf2420c8a21d31c6', 'libphonon4qt5-data': '7d21e5516ef76e8e9c4398c6cf869fd1344da556b820fd977559ce0b0c51d0c4', 'libpcp-web1': 'b850af59248738332f786078ede00d378a3f72091400dfb16934ee42af852c1d', 'libpcp-gui2': '34056baa63735a48cddb1221c4044583477dcf2722cffd212a0dcd0a6869ef6a', 'php8.6-igbinary': 'a51b67072a329fc877b9d5ef8d1a52b909d6ef79c441c5312d237e3b0dda165f', 'libqhull8.0': '698bdfe8d52b7293451f5bb7da8bffb6139a53a87299949cd6ec3d7fa973aa42', 'okteta': '06e9ebabb6f6c6186cf8bb061b0f4b3b6e90e02dd26906daca96ea725305815a', 'libvtk9.6': 'be9596ff4733becbb1bf212612292023628a1b8c6da7094eae9a5ef096f30c99', 'libgumbo4': '8ae16153278cf7a93506b088cb8bac3ecc96026ef0507c7bcf88a99041e9e167'}  # gitleaks:allow - public source SHA256
TEXT = {'libglycin-gtk4-2-0': ('isolerade bildinläsare för GNOME', ['Glycin tillhandahåller isolerade, modulära bildinläsare för att avkoda bilder till GDK-texturer, redigera bilder och extrahera bildmetadata. Glycin är en nyare generation av bildinläsning än gdk-pixbuf.', 'Detta paket innehåller ett delat biblioteksgränssnitt för glycin som ger integration med GDK och GTK4.']), 'python3-nltk': ('Python 3-bibliotek för naturlig språkbehandling', ['Natural Language Toolkit (NLTK) är en ledande plattform för att bygga Python-program som arbetar med mänskliga språkdata. Det tillhandahåller lättanvända gränssnitt till över 50 textkorpusar och lexikala resurser som WordNet samt en uppsättning textbehandlingsbibliotek för klassificering, tokenisering, ordstamsreduktion, ordklasstaggning, parsning och semantisk slutledning.', 'Detta paket innehåller modulerna för Python 3.']), 'odbcinst': ('hjälpprogram för åtkomst till ODBC-konfigurationsfiler', ['UnixODBC är en implementation av standarden Open Database Connectivity, ett abstraktionslager för databaser som gör det möjligt att använda många olika relationsdatabaser via ett enda bibliotek.', 'Detta paket innehåller hjälpprogrammet odbcinst, som låter paket med ODBC-drivrutiner installera och hantera sina drivrutinsinställningar.']), 'layer-shell-qt': ('använd Waylands wl-layer-shell-protokoll – insticksmodul', ['En Qt-komponent som låter program använda Waylands wl-layer-shell-protokoll.', 'Detta paket innehåller insticksmodulen.']), 'libfcitx5config6': ('Fcitx Input Method Framework v5 – konfigurationsbibliotek', ['Fcitx5 är nästa generation av inmatningsramverket fcitx. Det ger en behaglig och modern inmatningsupplevelse med intuitiva grafiska konfigurationsverktyg. Ramverket är mycket utbyggbart och stöder verktygslådorna GTK+ och Qt, D-Bus-gränssnitt, en mängd skrivbordsmiljöer och ett utvecklarvänligt API.', 'Några av de nya funktionerna är stöd för både Wayland och Xorg samt möjligheten att efterlikna IBus Input Method Framework för att ge bättre kompatibilitet mellan olika Linuxdistributioner och skrivbordsmiljöer.', 'Detta paket tillhandahåller konfigurationsbibliotek för fcitx5.']), 'libpcp-mmv1': ('klientbibliotek för Performance Co-Pilot Memory Mapped Value', ['Paketet libpcp-mmv1 innehåller den körmiljö som krävs av ett program som använder Memory Mapped Value-instrumentering för att exportera instrumenteringsdata under körning till Performance Co-Pilot-infrastrukturen.', 'Performance Co-Pilot tillhandahåller en gemensam abstraktion för alla relevanta prestandadata i ett system och låter klientprogram enkelt hämta och bearbeta valfri delmängd av dessa data.']), 'libfcft4t64': ('bibliotek för inläsning av teckensnitt och rastrering av glyfer', ['fcft är ett litet bibliotek för inläsning av teckensnitt och rastrering av glyfer, byggt ovanpå FontConfig, FreeType2 och pixman.', 'Det kan läsa in och cacha teckensnitt från en namnsträng i fontconfig-format, till exempel Monospace:size=12, med valfria användarkonfigurerade reservteckensnitt.', 'När ett teckensnitt har lästs in går det att rastrera glyfer. Då undersöks först det primära teckensnittet. Om det saknar den begärda glyfen undersöks användarens eventuella reservteckensnitt. Om inget av dem har glyfen kontrolleras listan över reservteckensnitt som FontConfig genererat.', 'Detta paket innehåller de delade biblioteken.']), 'libphonon4qt5-data': ('övergångspaket för libphonon-l10n', ['Phonon är ett multimediagränssnitt för Qt 5 som tillhandahåller ett uppgiftsorienterat abstraktionslager för inspelning, mixning, bearbetning och uppspelning av ljud- och videoinnehåll.', 'Detta är ett övergångspaket för migrering till libphonon-l10n. Det kan tas bort utan risk.']), 'libpcp-web1': ('bibliotek för dataimport i Performance Co-Pilot', ['Paketet libpcp-web1 innehåller den körmiljö som en PMDA behöver för att tolka och extrahera mätvärden från en JSON-fil.', 'Performance Co-Pilot tillhandahåller en gemensam abstraktion för alla relevanta prestandadata i ett system och låter klientprogram enkelt hämta och bearbeta valfri delmängd av dessa data.']), 'libpcp-gui2': ('bibliotek med grafiska klientverktyg för Performance Co-Pilot', ['Paketet libpcp-gui2 innehåller den körmiljö som krävs av alla övervakningsverktyg som använder tidshanteringstjänsterna i pmtime(1).', 'Performance Co-Pilot tillhandahåller en gemensam abstraktion för alla relevanta prestandadata i ett system och låter klientprogram enkelt hämta och bearbeta valfri delmängd av dessa data.']), 'php8.6-igbinary': ('igbinary-serialiserare för PHP', ['Igbinary kan ersätta PHP:s vanliga serialiserare. I stället för en tids- och utrymmeskrävande textrepresentation lagrar igbinary PHP:s datastrukturer i kompakt binär form. Besparingarna är betydande när memcached eller liknande minnesbaserad lagring används för serialiserade data.']), 'libqhull8.0': ('beräkning av konvexa höljen och relaterade strukturer – delat bibliotek', ['Qhull beräknar konvexa höljen, Delaunay-trianguleringar, halvrymdssnitt kring en punkt, Voronoi-diagram, Delaunay-trianguleringar för den mest avlägsna punkten och Voronoi-diagram för den mest avlägsna punkten. Det fungerar i två, tre, fyra och högre dimensioner.', 'Detta paket innehåller det delade C-biblioteket.']), 'okteta': ('hexadecimal redigerare för binärfiler', ['Okteta är en enkel redigerare för filers rådata. Den här typen av program kallas också hexadecimal redigerare eller binärredigerare.', 'Dessa data visas på två sätt, som bytevärden i numerisk form och som tecknen som hör till värdena. Värden och tecken kan visas i två kolumner, som i traditionella hexredigerare, eller på rader med värdet ovanför tecknet. Både värdena och tecknen kan redigeras.', 'Utöver vanlig redigering innehåller Okteta en mindre uppsättning verktyg, bland annat en tabell med avkodningar till vanliga enkla datatyper, en tabell med alla möjliga byte och deras motsvarande tecken och värden, en infovy med statistik, en kontrollsummeberäknare, ett filterverktyg och ett verktyg för strängextraktion.']), 'libvtk9.6': ('VTK-bibliotek', ['Visualization Toolkit (VTK) är ett öppet programvarusystem för 3D-grafik, bildbehandling och visualisering.', 'Detta paket tillhandahåller de delade biblioteken som behövs för att köra C++-program som använder VTK.']), 'libgumbo4': ('HTML5-parser helt i C', ['Gumbo implementerar HTML5:s parsningsalgoritm som ett rent C99-bibliotek utan externa beroenden. Det är utformat för att fungera som en byggsten för andra verktyg och bibliotek, till exempel kodgranskare, validerare, mallspråk samt verktyg för refaktorisering och analys.'])}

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
