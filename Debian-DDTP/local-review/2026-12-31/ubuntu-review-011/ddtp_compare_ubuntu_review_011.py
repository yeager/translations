#!/usr/bin/env python3
"""Source comparison of selected Ubuntu drafts. All output remains advisory."""
import json,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha,candidate_sha
ROOT=Path(__file__).resolve().parent
NOTES={
'hedgewars-data':'Maps, scripts, themes, images, sounds and level data are preserved.',
'pcb-rnd-export':'Vector, raster, Gerber, OpenSCAD, pick-and-place and BOM formats are preserved.',
'pcb-rnd-import-net':'Replace literal footprint translation with PCB component terminology.',
'python3-ci-info':'Python implementation and continuous integration environment are preserved.',
'python3-conda-package-streaming':'Partial downloads and local archive metadata are preserved.',
'python3-w3lib':'Restore the source list structure and use Swedish terms for HTML snippets and dictionaries.',
'fonts-summersby':'TrueType, partial Unicode coverage and screen legibility are preserved.',
'python3-aubio':'Audio segmentation, onset, pitch and beat processing are preserved.',
'python3-fiona':'Correct Swedish wrapper grammar and preserve the Python API and virtual file systems.',
'python3-paginate':'Page-by-page navigation and list splitting are preserved.',
'python3-prefixed':'Built-in float and SI/IEC prefixes are preserved.',
'python3-pydispatch':'Signal registration, routing and Python 3 package are preserved.',
'python3-skyfield':'Astronomical positions and the stated angular tolerance are preserved.',
'python3-slixmpp':'Threadless means without threads, not wireless. Restore list structure and literal identifiers.',
'fonts-georgewilliams':'The three font family names are preserved.',
'libjsonp-java':'Reference implementation and both JSON API approaches are preserved.',
'python3-asciitree':'Tree rendering, Unicode and custom traversal are preserved.',
'python3-ulid':'Restore separate feature bullets and clarify 128-bit compatibility.',
'fonts-oldstandard':'Historical typeface and source files are preserved.',
'fonts-rufscript':'Handwriting style, Latin coverage and tool names are preserved.',
}
def wrap(s):
 return textwrap.fill(s,width=76,initial_indent=' ',subsequent_indent=' ')
def write(name,obj):
 (ROOT/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
rows=json.loads((ROOT/'DDTP-ubuntu-review-selection-011.json').read_text())
proposals=[]
for r in rows:
 name=r['package']; r['comparison_note']=NOTES[name]
 r['comparison']='needs_correction' if name in ('pcb-rnd-import-net','python3-w3lib','python3-fiona','python3-slixmpp','python3-ulid') else 'equivalent'
 if r['comparison']!='needs_correction':continue
 short=r['candidate_short'];long=r['candidate_long']
 if name=='pcb-rnd-import-net':
  long=wrap('Importera nätlistor och information om komponenternas kortavtryck från edif, ltspice, mentor graphics, gschem och tinycad.')
 elif name=='python3-fiona':
  long=long.replace('ett Python-wrapper runt OGR-biblioteket för vektordatabstraktion.',
                    'ett Python-gränssnitt till OGR-biblioteket för vektordata.')
  long=long.replace('komprimerade virtuella','ZIP-baserade virtuella')
 elif name=='python3-w3lib':
  long=(wrap('Python-modul med enkla, återanvändbara funktioner för URL:er, HTML, formulär och HTTP som saknas i Pythons standardbibliotek.')+'\n .\n'
   +' Modulen kan exempelvis användas för:\n'
   +'\n'.join('  - '+x for x in ['att ta bort kommentarer eller taggar från HTML-fragment',
    'att extrahera bas-URL:er från HTML-fragment','att översätta entiteter i HTML-strängar',
    'att koda multipart/form-data','att omvandla råa HTTP-rubriker till ordböcker och omvänt',
    'att konstruera HTTP-autentiseringsrubriker','att sammanfoga URL:er enligt RFC',
    'att sanera URL:er som webbläsare gör','att extrahera argument från URL:er'])+'\n .\n'
   +wrap('Koden för w3lib var ursprungligen en del av Scrapy men bröts senare ut för att bli mer återanvändbar och ge ett användbart bibliotek med webbfunktioner utan beroende av Scrapy.'))
 elif name=='python3-slixmpp':
  short='Händelsebaserat XMPP-bibliotek utan trådar för Python 3'
  long=(wrap('Slixmpp är en vänligt sinnad förgrening av SleekXMPP. Målet är att förbättra bibliotekets kärna genom att ta bort alla trådar och använda en händelsebaserad metod.')+'\n .\n'
   +' Funktioner i biblioteket:\n'
   +'  - Inga trådar. Se http://blog.louiz.org/slixmpp. Alla delar av API:et\n'
   +'    som är beroende av trådar har tagits bort.\n'
   +'  - Inget stöd för Python < 3.4. Det gör att många tillfälliga lösningar\n'
   +'    och andra speciallösningar kan tas bort.\n'
   +'  - Ingen bakåtkompatibilitet med äldre versioner av SleekXMPP. Exempelvis\n'
   +'    har saker som ”addHandler = add_handler” tagits bort.\n .\n'
   +wrap('Använd biblioteket om du föredrar att inte använda trådar i ditt program. Om trådar inte stör dig, eller om du behöver stöd för Python 2, bör du i stället använda SleekXMPP.'))
 elif name=='python3-ulid':
  long=(wrap('En ULID är en universellt unik, lexikografiskt sorterbar identifierare. Den:')+'\n .\n'
    +'  - är 128 bitar lång och kompatibel med UUID\n'
    +'  - medger 1,21e+24 unika ULID per millisekund\n'
    +'  - kan sorteras lexikografiskt\n'
    +'  - kodas normalt som en sträng med 26 tecken, jämfört med 36 för UUID\n'
    +'  - använder Crockfords base32 för effektivitet och läsbarhet\n'
    +'    (5 bitar per tecken)\n'
    +'  - är skiftlägesokänslig\n'
    +'  - innehåller inga specialtecken och är säker att använda i URL:er')
 assert (short,long)!=(r['candidate_short'],r['candidate_long'])
 proposals.append(dict(r,candidate_short=short,candidate_long=long,
   previous_sha256=r['candidate_sha256'],candidate_sha256=sha(short,long),
   language_checked=True,review_note=NOTES[name]))
write('DDTP-ubuntu-comparisons-011.json',rows)
write('DDTP-ubuntu-proposals-011.json',proposals)
