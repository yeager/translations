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
EXPECTED_SOURCE = {'hexedit': '36dec2599440535f96bdbcd1babc822c73ad21ebdc8896e516ccfb383d6cb1a4', 'libhdf5-openmpi-320': '2c7cecb7f0b6ab22041c3987c286ea53e02a8ffbb4e4478a91f973f446abef72', 'maxima': 'cbf5bdb8fa170eb94d6ba1f343d8af44e2b1a6ad88790ac57523c0043428acaf', 'mutter': 'f3e94852b564959a8a09697b62c62eaa5bb4f6d51a38e36415598f8a887d4dbc', 'libgdbm-compat4t64': '7ced9599c869afc8d456cee6f15fcb39643ac85b9c6de388e375e4f5a1c49562', 'gir1.2-evince-3.0': '89352497028fb7138758aaf09b89aca6e7cdd6e6c60c2d953db468f992763135', 'yoshimi': '68fbb937f47a3f1dc8d0cc4afc36ab5f40315ace69864b4a1d693e3ad56bb8dc', 'fontforge': '9fbfc9a3706873a5ccb0aba276f84e8d049bbc309627b81740d3fc1d971695c4', 'lzma': '7dbfe56adf82933501dcec747650f0c7d94c8a3006e02ba50d6baaaee9732203', 'libboost-python1.92.0': '0fdff1813614698ee98f9a290c9548bc4f6238fe5819e197a4d54df2fdccc907', 'fop': '9a580d73ded55912e73d555e27498bbfcc9735f3a6a833658117da11db8aada3'}  # gitleaks:allow - public source SHA256
TEXT = {'hexedit': ('visare och redigerare i hexadecimal eller ASCII för filer eller enheter', ['hexedit visar ett mål både hexadecimalt och i ASCII. Målet kan vara en enhet eller en fil. Det går att redigera och söka i målet. Det finns också funktioner för att kopiera och klistra in samt spara till fil. Målet kan kortas av eller utökas. Alla ändringar visas i fetstil.', 'hexedit lämpar sig väl för att redigera eller granska mycket stora filer eller enheter, som hårddiskar och deras partitioner eller flashenheter. Dessa läses inte in i sin helhet eftersom hexedit läser in en bit i taget.', 'hexedit kan användas av programmerare för flera olika uppgifter. Det är också användbart för felsökning, digitalforensiska undersökningar och återställning efter digitala katastrofer.']), 'libhdf5-openmpi-320': ('HDF5 – körfiler för C, OpenMPI-version', ['Hierarchical Data Format 5 (HDF5) är ett filformat och bibliotek för lagring av vetenskapliga data. HDF5 utformades och implementerades för att avhjälpa bristerna i HDF4.x. Det har en kraftfullare och flexiblare datamodell, stöder filer större än 2 GB och stöder parallell in- och utmatning.', 'Detta paket innehåller körfilerna för C för användning med OpenMPI.']), 'maxima': ('datoralgebrasystem – grundsystem', ['Maxima är ett program för helt symboliska beräkningar. Det har fullständigt stöd för symbolisk bearbetning av polynom, matriser och rationella funktioner, integrering, Todd–Coxeter-metoder för analys av ändliga grupper, grafritning och flyttalsberäkningar med multipel precision. Det har en symbolisk källkodsavlusare för Maxima-kod. Maxima bygger på det ursprungliga Macsyma som utvecklades vid MIT på 1970-talet. Det är tämligen tillförlitligt, har bra skräpsamling och saknar minnesläckor. Det levereras med hundratals självtester.', 'Detta paket innehåller de huvudsakliga körbara filerna och grundsystemets filer.']), 'mutter': ('exempel på fönsterhanterare som använder GNOME:s fönsterhanteringsbibliotek', ['Mutter är en visningsserver för Wayland samt ett fönsterhanterings- och kompositeringsbibliotek för X11. Det innehåller funktioner för bland annat fönsterhantering, fönsterkompositering, fokusspårning, hantering av arbetsytor, tangentbindningar och bildskärmskonfiguration.', 'Internt använder det en förgrening av Cogl, ett abstraktionsbibliotek för maskinvaruacceleration som förenklar användningen av OpenGL-pipelines, samt en förgrening av Clutter, en verktygslåda för scengrafer och användargränssnitt.', 'Detta paket innehåller den körbara filen mutter. Den kan användas som fristående fönsterhanterare men är främst avsedd för felsökning.']), 'libgdbm-compat4t64': ('GNU dbm-databasrutiner – körversion med stöd för äldre gränssnitt', ['GNU dbm (gdbm) är ett bibliotek med databasfunktioner som använder utökningsbar hashning och fungerar på liknande sätt som standardfunktionerna dbm i UNIX.', 'Den grundläggande användningen av gdbm är att lagra nyckel/värde-par i en datafil och därmed tillhandahålla en beständig version av den abstrakta datatypen ordbok (hash för Perl-programmerare). Detta paket innehåller biblioteksfiler som krävs för att köra äldre program som använder det gamla dbm-gränssnittet. För nya program bör det moderna gränssnittet i libgdbm6t64 och libgdbm-dev användas.']), 'gir1.2-evince-3.0': ('GObject-introspektionsdata för Evince-biblioteken', ['Detta paket innehåller introspektionsdata för biblioteken libevview och libevdocument.', 'Evince är en enkel dokumentvisare för flersidiga dokument. Den kan visa och skriva ut filer i formaten PostScript (PS), Encapsulated PostScript (EPS), DjVu, DVI, Portable Document Format (PDF) och XML Paper Specification (XPS). När dokumentet stöder det går det också att söka efter text, kopiera text till urklipp, följa hypertextlänkar och använda innehållsförteckningens bokmärken.', 'Det kan användas av paket som använder GIRepository-formatet för att generera dynamiska bindningar.']), 'yoshimi': ('programsyntesator ursprungligen baserad på ZynAddSubFX2', ['Yoshimi är en programsynthesizer för GNU/Linux, baserad på ZynAddSubFX 2.4.0.', 'Yoshimi bibehåller ljud- och instrumentkompatibiliteten men har nu utökade funktioner och bättre tillgänglighet.']), 'fontforge': ('teckensnittsredigerare', ['FontForge är en teckensnittsredigerare. Använd den för att skapa, redigera och konvertera teckensnitt i bland annat OpenType-, TrueType-, UFO-, CID-keyed- och Multiple Master-format.', 'Detta paket tillhandahåller också följande program och verktyg.\n fontimage – skapar en miniatyrbild av ett teckensnitt\n fontlint – söker efter vissa vanliga fel i teckensnitt\n sfddiff – jämför två teckensnittsfiler']), 'lzma': ('komprimering och dekomprimering i LZMA-format – kommandoradsverktyg', ['Lempel-Ziv-Markov chain Algorithm är en komprimeringsmetod baserad på den välkända LZ77-algoritmen och introducerades först av 7-Zip för användning i 7z-arkiv.', 'De främsta egenskaperna är en mycket hög komprimeringsgrad med hög RAM-förbrukning samt snabb dekomprimering med låg RAM-förbrukning. Egenskaperna gör metoden väl lämpad för inbyggda system, till exempel för komprimering av ROM (fast programvara).', 'Detta paket tillhandahåller kommandoradsverktyget lzma, som har ett välbekant gränssnitt liknande gzip.']), 'libboost-python1.92.0': ('Boost.Python-biblioteket', ['Detta paket ingår i samlingen Boost C++ Libraries.', 'Boost Python Library används för att snabbt och enkelt exportera ett C++-bibliotek till Python så att Python-gränssnittet liknar C++-gränssnittet. Det är utformat för att påverka din C++-design så lite som möjligt. I de flesta fall behöver du inte ändra dina C++-klasser för att använda dem med Boost.Python. Systemet ska helt enkelt ”återspegla” dina C++-klasser och funktioner i Python. Viktiga funktioner i Boost.Python omfattar stöd för underklassning av tilläggstyper i Python, åsidosättning av virtuella funktioner i Python, överlagring av medlemsfunktioner och automatisk inkapsling av numeriska operatorer.', 'Ett av paketen med Python-tolken krävs för att använda de skapade tilläggen.']), 'fop': ('XML-formaterare som drivs av XSL Formatting Objects (XSL-FO) – program', ['FOP är ett Javaprogram som läser ett träd av formateringsobjekt och omvandlar det till en rad olika utdataformat, däribland AFP, PCL, PDF, PNG, PostScript, RTF, TIFF och oformaterad text, eller visar resultatet på skärmen.', 'Trädet av formateringsobjekt kan vara ett XML-dokument som genererats av en XSLT-motor som xalan, eller överföras i minnet som ett DOM-dokument eller, i fallet xalan, som SAX-händelser.', 'Detta paket innehåller kommandoradsverktyget fop.'])}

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
  if name == 'fontforge':
   parts=long.split('\n .\n')
   parts[1] = (' Detta paket tillhandahåller också följande program och verktyg:\n'
               '  fontimage - skapar en miniatyrbild av ett teckensnitt\n'
               '  fontlint  - söker efter vissa vanliga fel i teckensnitt\n'
               '  sfddiff   - jämför två teckensnittsfiler')
   long='\n .\n'.join(parts)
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
