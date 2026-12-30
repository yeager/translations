#!/usr/bin/env python3
import json,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_autonomous_intake import write_json
root=Path(__file__).resolve().parent
T={
'texlive-lang-cjk':('TeX Live – kinesiska, japanska och koreanska (bas)',[
'Paket som stöder kinesiska, japanska och koreanska, inklusive makron, teckensnitt och dokumentation. Även thailändska i c90-kodningen ingår eftersom teckensnitten delvis överlappar. Standardstöd för thailändska finns i collection-langother. Ytterligare CJK-paket finns i respektive språksamling.',
'Detta paket innehåller följande CTAN-paket:',
'c90 – c90-teckenkodning för thailändska',
'cjk-gs-integrate – Verktyg för att integrera CJK-teckensnitt i Ghostscript',
'cjkpunct – Justerar placering och kerning för CJK-skiljetecken',
'evangelion-jfm – Ett japanskt teckensnittsmått med stöd för många avancerade funktioner',
'fixjfm – Korrigerar JFM (för *pTeX)',
'garuda-c90 – TeX-stöd (från CJK) för teckensnittet garuda',
'jfmutil – Verktyg för att bearbeta pTeX-utökad TFM och VF',
'norasi-c90 – TeX-stöd (från CJK) för teckensnittet norasi',
'pxtatescale – Korrigering av grafikdrivrutinen för skalning i pTeX:s vertikala riktning',
'xcjk2uni – Konverterar CJK-tecken till Unicode i pdfTeX',
'zitie – Skapar övningsblad för kalligrafi med CJK-tecken',
'zxjafont – Ställer in japanska teckensnittsfamiljer för XeLaTeX']),
'lilypond':('Program för notsättning',[
'LilyPond är ett automatiserat system för notgravyr. Det producerar noter från filer med en beskrivning på hög nivå.',
'LilyPond stöder många slags notationskonstruktioner, däribland ackordbeteckningar, trumnotation, generalbas, förslag, gitarrtabulatur, modern notation (klusternotation och rytmisk gruppering), tremolon, nästlade rytmiska grupper i godtyckliga förhållanden och mycket mer.',
'LilyPonds textbaserade språk för musikinmatning kan integreras i LaTeX, HTML och Texinfo. Därmed kan enstaka notblad eller musikvetenskapliga avhandlingar skrivas från en enda källa. Form och innehåll hålls åtskilda. Med LilyPonds automatiska sättning behöver användaren inga typografiska expertkunskaper för att skapa bra notation.',
'LilyPond kan skapa tryckunderlag i PDF, PostScript, SVG eller TeX samt MIDI för uppspelning. LilyPond exporteras från gränssnitten Rosegarden och NoteEdit och kan importera ABC, ETF och MIDI.',
'LilyPond ingår i GNU-projektet.'])
}
out=[]
for r in json.loads((root/'DDTP-ranked-draft-review-input-018.json').read_text()):
 n=r['package']
 if n not in T:continue
 short,paras=T[n]
 long='\n .\n'.join(textwrap.fill(p,75,initial_indent=' ',subsequent_indent=' ',break_on_hyphens=False) for p in paras)
 row=dict(r,candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=True,
  review_stage='yeager_local',advisory_only=True,review_note='Compared all source paragraphs, package names, supported formats and technical terms.')
 validate(row)
 assert sha(row['original_short'],row['original_long'])==row['source_sha256']
 assert not structure_issues(row['original_long'],long),(n,structure_issues(row['original_long'],long))
 assert not issues(row),(n,issues(row))
 out.append(row)
write_json(root/'DDTP-ranked-curated-019.json',out)
print('Curated',len(out))
