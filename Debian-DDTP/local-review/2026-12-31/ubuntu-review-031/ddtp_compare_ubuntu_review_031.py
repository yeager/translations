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
rows=json.loads((root/'DDTP-ubuntu-review-selection-031.json').read_text())
proposals=[]; equivalent=[]
for r in rows:
 n=r['package']; s=r['candidate_short']; l=r['candidate_long']; note=None
 if n=='fonts-paktype':
  s='Fria OpenType-typsnitt för urdu från PakType'
  l=wrap('Det här är två fria OpenType-typsnitt för urdu (Naqsh och Tehreer), formgivna och utvecklade av volontärerna på PakType.')
  note='Distinguish free fonts and preserve names.'
 elif n=='fonts-tiresias':
  l=wrap('Det här är en familj av realistiska sansseriftypsnitt som utformades för bästa möjliga läsbarhet för personer med nedsatt syn vid Scientific Research Unit på Royal National Institute of the Blind i London.')
  note='Clarify the institutional attribution.'
 elif n=='fonts-yozvox-yozfont-standard-kana':
  s='Japanskt proportionellt OpenType-typsnitt i handskriftsstil (standardkana)'
  l=wrap('YOzFont är ett japanskt typsnitt i handskriftsstil som följer ”JIS X 0213:2004” och innehåller minst 10 000 tecken, inklusive hiragana, katakana och kanji.')+'\n .\n'+wrap('Det är ”Meiryo-kompatibelt”, liknar Microsofts Meiryo och har proportionella tecken (utom japanska tecken) och stort radavstånd.')+'\n .\n'+wrap('Det innehåller ”YOzFont (standard kana) / YOzFont Bold”.')
  note='Clarify font properties and agreement.'
 elif n=='libxmlbird1t64':
  l=wrap('XML Bird är ett bibliotek för att tolka dokument skrivna i Extensible Markup Language (XML). Tolken är skriven i Vala och stöder Vala-iteratorer. Det gör det möjligt att gå igenom alla taggar och attribut i dokumentet med foreach-satsen.')
  note='Correct XML spelling and agreement.'
 elif n=='python3-ahocorasick':
  l=wrap('Ett snabbt och minneseffektivt bibliotek för exakt eller approximativ sökning efter flera strängmönster samtidigt i en inmatad text. Biblioteket tillhandahåller Python-modulen ahocorasick, som kan användas som ett vanligt dict-liknande prefixträd eller omvandlas till en automat för effektiv Aho-Corasick-sökning.')
  note='Clarify trie and automaton terminology.'
 elif n=='python3-babeltrace':
  s='Python 3-bindningar till Babeltrace'
  l=wrap('Babeltrace tillhandahåller bibliotek för läsning och skrivning av spår samt en spårkonverterare. Tillägg kan skapas för olika spårformat för att möjliggöra konvertering till och från andra format som stöds.')+'\n .\n'+wrap('Detta paket innehåller Python 3-bindningar till babeltrace.')
  note='Clarify conversion in both directions.'
 elif n=='python3-bel-resources':
  l=wrap('Detta paket tillhandahåller ett Python 3-gränssnitt och verktyg för BEL-resursfiler.')
  note='Normalize Python version spelling.'
 elif n=='python3-ccdproc':
  l=wrap('Paketet ccdproc innehåller många av de verktyg som behövs för att bearbeta CCD-bilder. Det bygger på ett ramverk som spårar hur fel fortplantas och vilka pixlar som är defekta under hela reduktionsprocessen.')
  note='Clarify error propagation and bad-pixel tracking.'
 elif n=='python3-ciso8601':
  l=wrap('Detta paket konverterar datum- och tidssträngar från ISO 8601 eller RFC 3339 till Python-objekt av typen datetime. Eftersom det är skrivet som en C-modul är det mycket snabbare än andra Python-bibliotek. Ciso8601 stöder bara en vanlig delmängd av ISO 8601-specifikationen.')
  note='Clarify the supported subset of the specification.'
 elif n=='python3-dep-logic':
  l=wrap('Detta bibliotek kräver Python 3.8 eller senare. För närvarande innehåller det två undermoduler:')+'\n  * dep_logic.specifier – en modul för att tolka och beräkna\n    versionsspecifikationer enligt PEP 440.\n  * dep_logic.markers – en modul för att tolka och beräkna\n    miljömarkörer enligt PEP 508.'
  note='Restore submodule list and standard identifiers.'
 elif n=='python3-docs-theme':
  s='Tema för Pythons kärndokumentation'
  l=wrap('Tema som används för dokumentationen av Pythons kärna och pakethantering.')
  note='Clarify the documentation scope.'
 elif n=='python3-drizzle':
  s='Kombinering av dithrade bilder för Python'
  l=reflow(l.replace('Python-callback','återanropsfunktion i Python').replace('mappar inmatningen till utmatningsbilden till C-koden','som mappar indatabilden till utdatabilden till C-koden'))
  note='Clarify mapping and callback terminology.'
 elif n=='python3-drms':
  l=reflow(l.replace('NetDRMS-webbplatser','NetDRMS-installationer').replace('solkoronan','solens korona'))
  note='Clarify local sites and solar terminology.'
 elif n=='python3-echo':
  l=wrap('Python Echo är ett litet bibliotek för att koppla återanropsfunktioner till ändringar i egenskapers tillstånd. De viktigaste funktionerna i Echo är:')+'\n  * Ett enkelt, egenskapsliknande gränssnitt för att övervaka\n    tillståndsändringar.\n  * Dekoratorsyntax för att skapa metoder som hämtar och sätter\n    egenskaper med återanrop, liknande @property.\n  * Kontextskapare för att fördröja eller ignorera återanrop.\n  * Hjälpfunktioner för att koppla återanropsegenskaper till\n    grafiska gränssnittselement (för närvarande stöds bara Qt).'
  note='Correct context manager terminology and restore list.'
 elif n=='python3-editables':
  s='Python-bibliotek för redigerbara wheel-paket'
  l=wrap('Detta bibliotek stöder skapande av wheel-paket som efter installation gör paket i en lokal katalog på sys.path tillgängliga i ”redigeringsläge”. Ändringar i paketets källkod blir då synliga för Python utan ominstallation.')
  note='Preserve wheel as the package format name.'
 elif n=='python3-ewah-bool-utils':
  l=wrap('EWAH Bool Array-komprimering är en ompaketerad version av komprimeringsmetoden ”Enhanced Word-Aligned Hybrid” (EWAH), tillgänglig från Python. Det är ett Python-gränssnitt till en metod för komprimerade bitarrayer för lagring av stora bitmängder.')
  note='Clarify compressed bit arrays and Python interface.'
 elif n=='python3-fabulous':
  l=wrap('Fabulous är ett Python-bibliotek som gör terminalapplikationers utdata mer tilltalande. Det låter dig skriva ut färger, bilder och stiliserad text i konsolen utan curses. Fabulous erbjuder också funktioner som gör Pythons vanliga loggningssystem enklare att använda.')
  note='Clarify console output and logging.'
 elif n=='python3-flake8-class-newline':
  s='flake8-tillägg för tom rad efter klassens metoddeklaration'
  l=wrap('PEP 8 rekommenderar en tom rad runt varje klassmetod. Se')+'\n https://www.python.org/dev/peps/pep-0008/#blank-lines\n'+wrap('flake8 är dock tvetydigt när det gäller en tom rad ovanför den första metoden.')+'\n .\n'+wrap('Detta tillägg skapades för att kräva en tom rad direkt efter metoddeklarationen.')
  note='Clarify blank-line rule and preserve source URL.'
 elif n=='python3-flake8-quotes':
  s='flake8-tillägg för kontroll av citattecken'
  l=" Lint/flake8-tillägg för citattecken med stöd för:\n  * dubbla citattecken\n  * enkla citattecken\n  * flerradiga citat\n  * \"'''\""
  note='Restore the list and preserve the literal quote example.'
 elif n=='python3-fontforge':
  s='Python-bindningar till typsnittsredigeraren FontForge'
  l=wrap('FontForge är en typsnittsredigerare. Använd den för att skapa, redigera och konvertera typsnitt i OpenType, TrueType, UFO, CID-keyed, Multiple Master och många andra format.')+'\n .\n'+wrap('Detta paket innehåller Python-modulerna fontforge och psMat, som ger åtkomst till FontForge för att bearbeta typsnitt.')
  note='Clarify bindings and supported formats.'
 if note is None or (s,l)==(r['candidate_short'],r['candidate_long']):
  r.update(comparison='equivalent',comparison_note=note or 'Source meaning and names preserved.')
  equivalent.append(dict(r,language_checked=True,review_note=r['comparison_note']))
 else:
  r.update(comparison='needs_correction',comparison_note=note)
  proposals.append(dict(r,candidate_short=s,candidate_long=l,previous_sha256=r['candidate_sha256'],candidate_sha256=sha(s,l),language_checked=True,review_note=note))
write('DDTP-ubuntu-comparisons-031.json',rows)
write('DDTP-ubuntu-proposals-031.json',proposals)
write('DDTP-ubuntu-equivalent-031.json',equivalent)
print('Corrected',len(proposals),'retained',len(equivalent))
