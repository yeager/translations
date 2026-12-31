#!/usr/bin/env python3
"""Local source comparisons for selected Ubuntu-derived drafts."""
import json,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
root=Path(__file__).parent
T={
'python3-mando':('Tolk för kommandoradsargument i Python 3','Mando försöker förenkla tolkningen av kommandoradsargument för flera kommandon. Det använder dekoratorer för att härleda standardkoden för argparse direkt från funktionsdeklarationerna.'),
'python3-mecavideo':('Pedagogiskt verktyg för att analysera videoinspelningar i mekanik','Du kan spåra rörelsen hos en eller flera punkter i videorutor och exportera positionsmätningarna till vanliga analysverktyg.'),
'python3-mf2py':('Parser för Microformats2 skriven i Python','Implementerar hela mf2-specifikationen, inklusive bakåtkompatibilitet med microformats1.'),
'python3-orbit-predictor':('Python-bibliotek för beräkning av satellitbanor','Orbit Predictor är ett Python-bibliotek som använder SGP4 för att beräkna hur banorna för objekt i omloppsbana runt jorden utvecklas, exempelvis satelliter och ISS.'),
'python3-overpy':('Python-gränssnitt till OpenStreetMap Overpass API','Overpy är ett avancerat Python-gränssnitt som gör det möjligt att ställa frågor till OpenStreetMap Overpass API med alla funktioner i dess frågespråk.'),
'python3-pyface':('Verktygsoberoende GUI-ramverk för Traits','Pyface-projektet innehåller ett verktygsoberoende abstraktionslager för grafiska gränssnitt som stöder Traits-paketets visualiseringsfunktioner. Du kan skriva kod mot Traits API (vyer, objekt, redigerare med mera) och låta pyface, det valda verktygspaketet och dess bakände sköta visningen.\n\nFöljande bakändar för grafiska gränssnitt stöds:\n* wxPython\n* PyQt\n* PySide'),
'python3-resampy':('Effektiv omsampling av signaler','Implementerar en bandbegränsad sinc-interpolationsmetod för konvertering av samplingsfrekvens.'),
}
out=[]
for r in json.loads((root/'DDTP-ubuntu-review-selection-037.json').read_text()):
 if r['package'] not in T:continue
 short,long=T[r['package']]
 long='\n .\n'.join('\n'.join(textwrap.fill(line,76,initial_indent=' ',subsequent_indent='   ' if line.startswith('* ') else ' ',break_long_words=False,break_on_hyphens=False) for line in p.splitlines()) for p in long.split('\n\n'))
 out.append(dict(r,candidate_short=short,candidate_long=long,previous_sha256=r['candidate_sha256'],candidate_sha256=sha(short,long),language_checked=True,second_pass_checked=True,review_stage='local_assistant_source_comparison',review_note='Compared source meaning, technical names and paragraph structure.'))
(root/'DDTP-ubuntu-proposals-037.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('Locally revised',len(out),'held',20-len(out))
