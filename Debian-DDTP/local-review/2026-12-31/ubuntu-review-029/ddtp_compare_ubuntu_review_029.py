#!/usr/bin/env python3
"""Compare source-matched Swedish drafts."""
import json,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
root=Path(__file__).resolve().parent
def wrap(s):
 return textwrap.fill(s,76,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False)
def reflow(s):
 return '\n .\n'.join(wrap(' '.join(p.split())) for p in s.split('\n .\n'))
def write(name,rows):
 (root/name).write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
rows=json.loads((root/'DDTP-ubuntu-review-selection-029.json').read_text())
proposals=[]; equivalent=[]
for r in rows:
 n=r['package']; s=r['candidate_short']; l=r['candidate_long']; note=None
 if n=='fonts-motoya-l-maruberi':
  l=wrap('Motoya-typsnittet skapades på 1950-talet med målet att vara vackert och lättläst.')+'\n .\n'+wrap('Det här paketet innehåller det rundade sansseriftypsnittet MotoyaLMaru W3 mono, ”Maruberi”.')
  note='Clarify the typeface name and style.'
 elif n=='fonts-quattrocento':
  s='Klassiskt, elegant, sakligt och kraftfullt romerskt typsnitt'
  l=wrap('De breda och öppna bokstavsformerna och den stora x-höjden gör typsnittet lättläst i brödtext vid små storlekar. De fina detaljerna, som bara syns i större storlekar, gör det också utmärkt för rubriker och annan visningstext.')
  note='Correct agreement and clarify display use.'
 elif n=='fonts-sil-galatia':
  l=l.replace('Det här för att underlätta','Detta underlättar').replace('Polytoniskt grekiska','Polytonisk grekiska').replace('slut-sigma','slutsigma')
  l=reflow(l); note='Correct grammatical agreement and clarify script support.'
 elif n=='libjpeg-tools':
  l=l.replace('Den här version','Den här versionen').replace('implementerades för','togs fram för')
  l=reflow(l); note='Correct agreement.'
 elif n=='libqt6pas6':
  s='Qt6-gränssnitt för Pascal'
  l=wrap('Tillhandahåller ett gränssnitt från Pascal-program till Qt6:s C++-bibliotek. Bindningen täcker inte hela Qt6-ramverket utan innehåller bara de klasser som behövs för att använda Qt6 som uppsättning gränssnittskomponenter i Lazarus.')
  note='Clarify Pascal bindings and Lazarus widgetset.'
 elif n=='libxml-easy-perl':
  l=wrap('XML::Easy är en samling moduler för bearbetning, parsning och serialisering av XML-data. Den är inriktad på att använda XML för datautbyte snarare än som märkspråk för huvudsakligen textdata. Den behandlar inga scheman och tolkar varken DTD:er eller andra typer av scheman. Den följer XML-specifikationen strikt, inklusive dess besvärliga detaljer, med undantag för de nämnda DTD:erna.')
  note='Clarify data interchange and schema handling.'
 elif n=='python3-astroml':
  l=wrap('AstroML är en Python 3-modul för maskininlärning och datautvinning som bygger på numpy, scipy, scikit-learn och matplotlib. Den innehåller ett växande bibliotek med statistiska rutiner och rutiner för maskininlärning för analys av astronomiska data i Python, inläsare för flera öppna astronomiska datamängder och en stor samling exempel på analys och visualisering av sådana datamängder.')
  note='Clarify data mining and loaders.'
 elif n=='python3-astroscrappy':
  s='Optimerad detektering av kosmisk strålning i Python'
  l=wrap('Astro-SCRAPPY är utformat för att detektera kosmisk strålning i bilder (numpy-arrayer) och bygger på Pieter van Dokkums L.A.Cosmic-algoritm. Parallellisering sker med OpenMP.')
  note='Use the operation described in the source rather than a literal title.'
 elif n=='python3-better-exceptions':
  s='Automatisk formatering av Python-undantag'
  l=wrap('Det här paketet förbättrar formateringen av Python-undantag med syntaxmarkering och kodavsnitt.')
  note='Clarify exception formatting.'
 elif n=='python3-caio':
  s='Asynkron fil-I/O för Linux, macOS eller Windows'
  l=wrap('Denna modul innehåller Python-bindningar till Linux AIO-API och ett enkelt asyncio-gränssnitt.')
  note='Correct platform spelling and wrapper agreement.'
 elif n=='python3-cffsubr':
  s='CFF-subrutinering med AFDKO tx'
  l=wrap('Detta är ett Python-gränssnitt till CFF-subrutineringen i AFDKO tx.')
  note='Clarify CFF subroutinizer interface.'
 elif n=='python3-colored-traceback':
  l=wrap('Färglägger automatiskt Pythons anropsspårningar för ohanterade undantag. colored_traceback kan användas både som modul och som körbar fil. Färgläggningen görs med pygments.')
  note='Clarify exception tracebacks.'
 elif n=='python3-crashtest':
  s='Underlättar hantering och inspektion av undantag'
  l=wrap('Python-bibliotek som underlättar hantering och inspektion av undantag.')
  note='Correct noun compounds.'
 elif n=='python3-fire':
  s='Skapa kommandoradsgränssnitt från Python-objekt'
  l=wrap('Python Fire är ett bibliotek som automatiskt skapar kommandoradsgränssnitt (CLI) från godtyckliga Python-objekt.')+'\n .\n  * Python Fire är ett enkelt sätt att skapa ett CLI i Python.\n  * Python Fire hjälper till att utveckla och felsöka Python-kod.\n  * Python Fire hjälper dig att utforska befintlig kod eller omvandla\n    andras kod till ett CLI.\n  * Python Fire underlättar övergången mellan Bash och Python.\n  * Python Fire förenklar användningen av Pythons interaktiva skal genom\n    att starta det med de moduler och variabler du behöver redan\n    importerade och skapade.'
  note='Restore list structure and clarify the Python REPL.'
 elif n=='python3-fitsio':
  l=l.replace('Numpy-gränssnitt','NumPy-gränssnitt').replace('cfitsio','CFITSIO').replace('sammanfogningar','tabellkopplingar')
  l=reflow(l); note='Clarify FITS access and single-table queries.'
 elif n=='python3-flake8-comprehensions':
  s='flake8-tillägg för bättre list-, mängd- och ordbokskomprehensioner'
  l=wrap('Detta tillägg för flake8 hjälper dig att skriva bättre list-, mängd- och ordbokskomprehensioner genom att tillämpa regler som förbättrar kodens läsbarhet och prestanda, exempelvis genom att undvika onödiga generatorer eller listanrop runt komprehensioner.')
  note='Use consistent plugin and comprehension terminology.'
 elif n=='python3-flask-migrate':
  l=wrap('Flask-Migrate är ett tillägg som hanterar SQLAlchemy-databasmigreringar för Flask-applikationer med hjälp av Alembic. Databasoperationerna anges som kommandoradsargument till kommandot flask db.')
  note='Clarify command-line arguments.'
 elif n=='python3-fontmath':
  l=wrap('Detta är ett matematikbibliotek för typsnitt som behövs av flera bibliotek för att skapa typsnitt.')
  note='Clarify which libraries require it.'
 elif n=='python3-ginga':
  l=l.replace('numpy-matriser','NumPy-arrayer').replace('sådana som finns','som finns').replace('programvaruingenjörer','programvaruingenjörer').replace('bildvisningsobjekt','objekt för bildvisning').replace('algoritmer för automatiska beskärningsnivåer','algoritmer för automatiskt val av intensitetsgränser').replace('plugin-ramverk','tilläggsramverk').replace('standardplugins','standardtillägg').replace('stjärnval/fwhm','val av stjärnor och FWHM')
  l=reflow(l); note='Clarify image intensity cuts and viewer plugins.'
 elif n=='python3-jupyter-sphinx-theme':
  s='Jupyter-tema för Sphinx (Python 3)'
  l=l.replace('narrativ dokumentation','berättande dokumentation').replace('Den integrerar','Temat integrerar').replace('menynavigering','menynavigering')
  l=reflow(l); note='Clarify theme reference.'
 if note is None or (s,l)==(r['candidate_short'],r['candidate_long']):
  r.update(comparison='equivalent',comparison_note=note or 'Source meaning and names preserved.')
  equivalent.append(dict(r,language_checked=True,review_note=r['comparison_note']))
 else:
  r.update(comparison='needs_correction',comparison_note=note)
  proposals.append(dict(r,candidate_short=s,candidate_long=l,previous_sha256=r['candidate_sha256'],candidate_sha256=sha(s,l),language_checked=True,review_note=note))
write('DDTP-ubuntu-comparisons-029.json',rows)
write('DDTP-ubuntu-proposals-029.json',proposals)
write('DDTP-ubuntu-equivalent-029.json',equivalent)
print('Corrected',len(proposals),'retained',len(equivalent))
