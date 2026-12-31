#!/usr/bin/env python3
"""Source comparisons for selected Ubuntu-derived drafts."""
import json,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
root=Path(__file__).parent
T={
'python3-deepmerge':('Sammanslagning av kapslade datastrukturer i Python','Deepmerge är ett flexibelt bibliotek för att slå samman kapslade datastrukturer i Python, exempelvis listor och ordböcker.'),
'python3-eagerpy':('Gränssnitt till olika flerdimensionella Python-arrayer','EagerPy är ett Python-ramverk för att skriva kod som fungerar direkt med PyTorch, TensorFlow, JAX och NumPy.'),
'python3-ebooklib':('Python 3-bibliotek för e-böcker','EbookLib är ett Python-bibliotek för EPUB2-, EPUB3- och Kindle-filer. Det kan läsa och skriva EPUB-filer programmatiskt. Stöd för Kindle är under utveckling.\n\nAPI:et är så enkelt som möjligt samtidigt som det stöder mer komplexa funktioner. Det stöder omslag, innehållsförteckning, läsordning, guide, metadata med mera.'),
'python3-extinction':('Lagar för utsläckning av ljus i interstellärt stoft','Extinction innehåller Cython-optimerade implementationer av empiriska lagar för utsläckning av ljus i stoft som beskrivs i astronomisk litteratur.'),
'python3-formencode':('Validering och formulärgenerering i Python 3','FormEncode är ett paket för validering och formulärgenerering. Valideringen kan användas separat från formulärgenereringen. Den fungerar på sammansatta datastrukturer där alla delar kan kapslas in i varandra. Den är fristående från HTTP och andra inmatningsmekanismer.\n\nDetta paket innehåller Python 3-versionen av FormEncode.'),
'python3-gammapy':('Python-paket för gammaastronomi','Gammapy är ett paket under utveckling som är knutet till Astropy. Det bygger på grundläggande vetenskapliga Python-bibliotek och tillhandahåller verktyg för att simulera och analysera gammahimlen för teleskop som CTA, H.E.S.S., VERITAS, MAGIC, HAWC och Fermi-LAT.'),
'python3-hdf4':('Python-gränssnitt till NCSA:s HDF4-bibliotek','Python-HDF4 tillhandahåller funktionerna i NCSA:s HDF4-bibliotek i ett objektorienterat Python-ramverk. API:erna SD (scientific dataset), VS (Vdata) och V (Vgroup) är implementerade. SD-datauppsättningar läses och skrivs via NumPy-arrayer. Python-HDF4 kan även läsa och ändra NetCDF-filer.\n\nDetta paket är en avknoppning av pyhdf (http://pysclint.sourceforge.net/pyhdf/).'),
'python3-hidapi':('Python-bindningar för libhidapi','Python-bindningar för libhidapi för arbete med mänskliga gränssnittsenheter som möss och tangentbord.'),
'python3-imageio-ffmpeg':('Python-gränssnitt till FFmpeg','Projektet tillhandahåller ett enkelt och tillförlitligt gränssnitt till FFmpeg för arbete med videofiler. Det implementerar två enkla generatorfunktioner för att läsa och skriva data från och till FFmpeg. De avslutar FFmpeg-processen tillförlitligt när de är klara. Projektet hanterar också publicering av plattformsspecifika Python-hjul med körbara FFmpeg-filer.\n\nBiblioteket ligger till grund för Imageios FFmpeg-tillägg men kan även användas fristående. Imageio erbjuder ett API på högre nivå och stöd för bland annat kameror och sökning i video.'),
'python3-jupytext':('Redigera Jupyter-anteckningsböcker som text','Jupytext gör det möjligt att arbeta med Jupyter-anteckningsböcker som vanliga textdokument i valfri utvecklingsmiljö och få tydliga, meningsfulla jämförelser vid versionshantering.'),
'python3-manimpango':('Pango-bindningar för Manim','Manim används för att skapa exakta animationer programmatiskt, vilket visas i 3Blue1Browns videor. Alla animationer skrivs som Python-kod och renderas med Manims kommandoradsverktyg.\n\nDetta paket tillhandahåller Pango-bindningarna för Manim.'),
}
out=[]
for r in json.loads((root/'DDTP-ubuntu-review-selection-041.json').read_text()):
 if r['package'] not in T:continue
 short,long=T[r['package']]
 long='\n .\n'.join(textwrap.fill(p,76,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in long.split('\n\n'))
 out.append(dict(r,candidate_short=short,candidate_long=long,previous_sha256=r['candidate_sha256'],candidate_sha256=sha(short,long),language_checked=True,second_pass_checked=True,review_stage='local_assistant_source_comparison',review_note='Compared source meaning, technical names and paragraph structure.'))
(root/'DDTP-ubuntu-proposals-041.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('Compared',len(out),'held',20-len(out))
