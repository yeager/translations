#!/usr/bin/env python3
"""Stage source-compared Ubuntu suggestions, batch 427."""
import fcntl,json,time
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha

REVIEW={'liblocale-maketext-lexicon-perl': ('Bakänder för lexikon i Locale::Maketext',
                                     ['Locale::Maketext::Lexicon är en Perl-modul som utökar '
                                      'Locale::Maketext med bakänder för att läsa lexikon från andra '
                                      'lokaliseringsformat, däribland gettext och msgcat. Den kan läsa från '
                                      'databaser, PO-filer och MO-filer.']),
 'libmoosex-types-perl': ('Moose-utökning för att organisera typer i bibliotek',
                          ['MooseX::Types låter utvecklare organisera och selektivt importera egna och '
                           'inbyggda typer i bibliotek i stället för att använda standardbeteendet där '
                           'typerna är globala. En praktisk bieffekt är att skrivfel också upptäcks vid '
                           'kompilering.',
                           'Huvudsyftet med modulen är att enkelt undvika konflikter mellan typnamn, '
                           'eftersom typernas interna fullständiga namn får bibliotekets namn som prefix. '
                           'Den tillhandahåller också några praktiska funktioner för arbete med '
                           'Moose-typer.']),
 'libnet-dbus-glib-perl': ('Utökning av Perl-bindningarna för D-Bus och GLib',
                           ['Net::DBus::GLib tillhandahåller en utökning av modulen Net::DBus som möjliggör '
                            'integrering med GLibs huvudslinga. För att integrera med huvudslingan hämtar du '
                            'en anslutning till bussen via metoderna i Net::DBus::GLib i stället för via den '
                            'vanliga modulen Net::DBus.']),
 'libpackage-constants-perl': ('Modul för att lista konstanter som definierats i ett paket',
                               ['Package::Constants listar alla konstanter som definierats i ett visst '
                                'paket. Det kan bland annat vara användbart för att automatiskt skapa '
                                '@EXPORT/@EXPORT_OK för en Constants.pm-fil.']),
 'r-cran-cvar': ('GNU R-paket för att beräkna Expected Shortfall och Value at Risk',
                 ['Beräkna Expected Shortfall (ES) och Value at Risk (VaR) från en kvantilfunktion, '
                  'fördelningsfunktion, slumptalsgenerator eller sannolikhetstäthetsfunktion. ES kallas '
                  'också Conditional Value at Risk (CVaR). Nästan alla kontinuerliga fördelningar kan anges. '
                  'Funktionerna är vektoriserade över argumenten. Beräkningarna görs direkt från '
                  'definitionerna, se exempelvis Acerbi och Tasche (2002) <doi:10.1111/1468-0300.00091>. Det '
                  'finns också visst stöd för GARCH-modeller.']),
 'r-cran-fgarch': ('GNU R-paket för finansiell ingenjörskonst – fGarch',
                   ['Det här paketet tillhandahåller funktioner för GARCH-volatilitetsmodellering och ingår '
                    'i Rmetrics, en samling paket för finansiell ingenjörskonst och beräkningsfinans som '
                    'skrivits och sammanställts av bland andra Diethelm Wuertz.',
                    'fGarch tillhandahåller funktioner för generaliserad autoregressiv betingad '
                    'heteroskedasticitetsmodellering.']),
 'r-cran-ggpubr': ('Publiceringsfärdiga diagram baserade på ggplot2',
                   ['Paketet ggplot2 är utmärkt och flexibelt för elegant datavisualisering i R. De diagram '
                    'som skapas som standard behöver dock formateras innan de kan publiceras. Syntaxen för '
                    'att anpassa ett ggplot är dessutom svåröverskådlig, vilket gör det svårare för forskare '
                    'utan avancerade programmeringskunskaper i R. ggpubr tillhandahåller lättanvända '
                    'funktioner för att skapa och anpassa publiceringsfärdiga diagram baserade på ggplot2. '
                    'Den här versionen innehåller uppdateringar för kompatibilitet med moderna R-paket och '
                    'anpassningsbara förval för formatering av p-värden (APA, AMA, NEJM, Lancet, GraphPad '
                    'och vetenskaplig notation) vid publicering. Den hanterar också glesa delmängder robust '
                    'i statistiska annoteringslager som stat_compare_means() och geom_pwc() och ger '
                    'informativa diagnostikmeddelanden när grupper hoppas över för att de inte går att '
                    'jämföra.']),
 'r-cran-jomo': ('GNU R för multipel imputering med flernivåmodeller',
                 ['I likhet med Schafer-paketet pan är jomo ett paket för multipel imputering med gemensamma '
                  'flernivåmodeller (Carpenter och Kenward, 2013) <doi: 10.1002/9781119942283>. Bland jomos '
                  'nya möjligheter finns hantering av binära och kategoriska data med latenta '
                  'normalfördelade variabler, användning av klusterspecifika kovariansmatriser och '
                  'imputering som är förenlig med den substantiella modellen.']),
 'r-cran-lhs': ('Latin hypercube-sampel',
                ['Tillhandahåller ett antal metoder för att skapa och utöka Latin hypercube-sampel och Latin '
                 'hypercube-sampel med ortogonala arrayer.']),
 'r-cran-loo': ('Effektiv korsvalidering med en utelämnad observation och WAIC för Bayesmodeller',
                ['Effektiv approximativ korsvalidering med en utelämnad observation (LOO) för Bayesmodeller '
                 'anpassade med Markovkedje-Monte Carlo, enligt Vehtari, Gelman och Gabry (2017) '
                 '<doi:10.1007/s11222-016-9696-4>. Approximationen använder Pareto-utjämnad viktad sampling '
                 '(PSIS), ett nytt förfarande för att regularisera vikter. Beräkningarna ger också '
                 'approximativa standardfel för skattade prediktionsfel och för jämförelser av '
                 'prediktionsfel mellan modeller. Paketet tillhandahåller även metoder för att använda '
                 'stapling och andra modellviktningsmetoder för att beräkna medelvärden av Bayesianska '
                 'prediktiva fördelningar.']),
 'r-cran-parameters': ('Bearbetning av modellparametrar',
                       ['Verktyg för att bearbeta parametrarna i olika statistiska modeller. Utöver '
                        'beräkning av p-värden, konfidensintervall och andra mått för ett stort antal '
                        'modeller (se modeller som stöds med funktionen insight::supported_models()) '
                        'innehåller paketet funktioner för att bootstrap-sampla eller simulera parametrar '
                        'och modeller, reducera antalet egenskaper genom egenskapsextraktion och '
                        'variabelurval samt beskriva data och variabler, exempelvis deras fördelning eller '
                        'jämnhet.']),
 'r-cran-rmpi': ('GNU R-paket med gränssnitt till MPI-bibliotek för distribuerad beräkning',
                 ['Det här CRAN-paketet tillhandahåller ett gränssnitt till MPI-API:et (Message-Passing '
                  'Interface). Det tillhandahåller också en interaktiv R-miljö med underordnade processer '
                  'där distribuerade statistiska beräkningar kan utföras.']),
 'syncthingtray-kde-plasma': ('KDE Plasma Desktop- och Dolphin-integrering för Syncthing',
                              ['Syncthing Tray är ett användarvänligt gränssnitt för Syncthing.',
                               'Det här paketet gör Syncthing lättare att använda genom integrering med '
                               'skrivbordet. Ett välbekant skrivbordsgränssnitt gör det enklare att lägga '
                               'till delade mappar och fjärrnoder samt koppla dem till varandra. Det ger '
                               'också snabb åtkomst till enhetens ID i form av en QR-kod, så att telefoner '
                               'enkelt kan läggas till i nätverket.',
                               'Syncthing Tray används också vanligen för att aktivera, övervaka och styra '
                               'Syncthings systemd-tjänst. Dessutom finns programmet ”syncthingctl” som '
                               'fjärrkontroll och det kan vara användbart i skript.',
                               'Syncthing är ett program för decentraliserad filsynkronisering och delning '
                               'av mappar mellan jämbördiga noder. Det är ett alternativ till Dropbox, '
                               'Google Drive och WebDAV. Syncthing uppfyller också, eller överträffar, de '
                               'krav på filsynkronisering som användare av iCloud, ownCloud eller Nextcloud '
                               'ställer.',
                               'Det här paketet innehåller en plasmoid för KDE Plasma Desktop och ett '
                               'KIO-insticksprogram. KIO-insticksprogrammet gör det möjligt att använda '
                               'Syncthing direkt i filhanteraren Dolphin, och plasmoiden ger bättre '
                               'integrering med KDE Plasma än brickprogrammet för flera skrivbord.'])}

def main():
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  existing={r['package'] for r in json.loads(s.EVIDENCE.read_text())}
  jobs=[]
  for raw in json.loads(Path('DDTP-ubuntu-source-review-427.json').read_text()):
   name=raw['package']
   if name not in REVIEW or name in existing:continue
   short,paras=REVIEW[name]
   row=s.draft(dict(raw,status='language_review',local_short=short,local_paragraphs=paras))
   if not row:
    print(name,'held by draft checks',flush=True);continue
   row.update(draft_variant='ubuntu',ubuntu_sources=raw['ubuntu_sources'])
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
      item=row,status='compared',protocol='local-assistant-source-v1',
      manual_note='Compared Ubuntu suggestion with Debian source and corrected wording and technical terms.',
      compared_at=time.time(),timestamp=time.time())
   jobs.append((row,entry))
  if jobs:
   s.stage(jobs)
   for _,entry in jobs:s.append(entry)
  print('Source-compared candidates processed',len(jobs),flush=True)

if __name__=='__main__':main()
