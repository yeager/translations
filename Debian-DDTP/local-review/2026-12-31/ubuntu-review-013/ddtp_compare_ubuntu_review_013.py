#!/usr/bin/env python3
"""Compare Ubuntu-derived drafts against their signed English sources."""
import json,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
ROOT=Path(__file__).resolve().parent
NOTES={
'python3-hmmlearn':'Unsupervised learning, inference and the supervised alternative are preserved.',
'python3-invocations':'Reusable tasks and import-only design are preserved.',
'python3-mariadb-connector':'DB API version, languages and client library are preserved.',
'python3-myst-parser':'Replace literal flavor with the Swedish term variant.',
'python3-pysubs2':'Subtitle formats and Whisper captions are preserved.',
'python3-wget':'Clarify that the download utility is written entirely in Python.',
'python3-wilderness':'A wrapper around argparse is not a shell program; clarify the short and long text.',
'fonts-jsmath':'TeX fonts and web rendering are preserved.',
'fonts-nerd-symbols':'Fallback fonts, aliases and icon glyphs are preserved.',
'gnome-icon-theme':'Replacement date and icon uses are preserved.',
'libxml-atom-perl':'Atom protocol implementation and client are preserved.',
'libxml-dumper-perl':'Clarify that dumped XML is read back into Perl.',
'python3-casacore':'Clarify the Python interface to the library.',
'python3-dateparser':'Restore separate list items and preserve literal date parsing examples.',
'python3-elgato-streamdeck':'Correct grammar and preserve separate device model names.',
'python3-engineio':'Standalone/WSGI modes, transports, compression and compatibility are preserved.',
'python3-openrazer':'Device types and library scope are preserved.',
'python3-pyee':'EventEmitter and callback behavior are preserved.',
'fonts-lohit-deva-marathi':'Lohit TrueType and Marathi are preserved.',
'fonts-seto':'Use neuter pronoun for typeface; preserve character sets and filename.',
}
FIX={'python3-myst-parser','python3-wget','python3-wilderness','libxml-dumper-perl',
     'python3-casacore','python3-dateparser','python3-elgato-streamdeck','fonts-seto'}
def wrap(s):
 return textwrap.fill(s,width=76,initial_indent=' ',subsequent_indent=' ')
def write(name,obj):
 (ROOT/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
rows=json.loads((ROOT/'DDTP-ubuntu-review-selection-013.json').read_text())
proposals=[]
for r in rows:
 name=r['package']; r['comparison_note']=NOTES[name]
 r['comparison']='needs_correction' if name in FIX else 'equivalent'
 if name not in FIX:continue
 short=r['candidate_short'];long=r['candidate_long']
 if name=='python3-myst-parser':
  short='Rik och utbyggbar Markdown-variant för teknisk dokumentation'
 elif name=='python3-wget':
  short='Nedladdningsverktyg skrivet helt i Python för Python 3'
 elif name=='python3-wilderness':
  short='Lätt omslutning av argparse för kommandoradsprogram'
  long=long.replace('ett lättviktigt skalprogram för argparse','en lätt omslutning av argparse')
 elif name=='libxml-dumper-perl':
  long=long.replace('konvertera den tillbaka till Perl.','konvertera den tillbaka till Perl.')
  long=long.replace('ett XML-format som kan laddas om eller nås av andra program','ett XML-format som kan läsas in igen eller användas av andra program')
  long='\n .\n'.join(wrap(' '.join(p.split())) for p in long.split('\n .\n'))
 elif name=='python3-casacore':
  long=long.replace('Detta är Python-omslaget runt biblioteket.','Detta är Python-gränssnittet till biblioteket.')
 elif name=='python3-dateparser':
  long=(wrap('dateparser tillhandahåller moduler för att enkelt tolka lokaliserade datum i nästan alla strängformat som vanligtvis förekommer på webbsidor.')+'\n .\n'
   +'  * Allmän datumtolkning för över 200 språkinställningar och många format\n'
   +'    oberoende av språk.\n'
   +"  * Tolkning av relativa datum som '1 min ago', '2 weeks ago',\n"
   +"    '3 months, 1 week and 1 day ago', 'in 2 days' och 'tomorrow'.\n"
   +"  * Tolkning av datum med tidszonsförkortningar eller UTC-avvikelser som\n"
   +"    'August 14, 2015 EST', 'July 4, 2013 PST' och '21 July 2013 10:15 pm +0500'.\n"
   +'  * Sökning efter datum i längre texter.\n'
   +'  * Stöd för icke-gregorianska kalendersystem.\n'
   +'  * Omfattande testtäckning.')
 elif name=='python3-elgato-streamdeck':
  long=(wrap('Detta är ett bibliotek med öppen källkod för Python 3 som används för att styra ett Elgato Stream Deck direkt, utan den officiella programvaran. Det kan användas för att skapa anpassade gränssnitt, exempelvis ett kontrollgränssnitt för hemautomatiseringsprogramvara.')+'\n .\n'
    +' För närvarande stöds följande Stream Deck-modeller:\n .\n'
    +' StreamDeck Original (både V1- och V2-hårdvaruvarianterna)\n StreamDeck Mini\n StreamDeck XL')
 elif name=='fonts-seto':
  long=long.replace('Den innehåller','Det innehåller')
 assert (short,long)!=(r['candidate_short'],r['candidate_long']),(name,'no change')
 proposals.append(dict(r,candidate_short=short,candidate_long=long,
   previous_sha256=r['candidate_sha256'],candidate_sha256=sha(short,long),
   language_checked=True,review_note=NOTES[name]))
write('DDTP-ubuntu-comparisons-013.json',rows)
write('DDTP-ubuntu-proposals-013.json',proposals)
