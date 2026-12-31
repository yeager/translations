#!/usr/bin/env python3
"""Curate selected Ubuntu matches against the cached signed Debian source."""
import json,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_autonomous_intake import write_json
from ddtp_structure_gate import structure_issues
ROOT=Path(__file__).resolve().parent
REVIEWS={
 'libapiguardian-java':('@API-annotering för ramverk och program',[
  'API Guardian tillhandahåller annoteringen @API för offentliga typer, metoder, konstruktörer och fält i ett ramverk eller program. Den anger deras status och stabilitetsnivå samt hur de är avsedda att användas av dem som använder API:t.'
 ],'Clarified the annotation and its intended API consumers.'),
 'libopentest4j-reporting-java':('Open Test Reporting',[
  'Open Test Reporting innehåller definitioner av och verktyg för två nya XML-baserade format för testrapportering. Formaten är oberoende av testramverk och programmeringsspråk men tillräckligt konkreta för att användas av exempelvis IDE:er, byggverktyg och rapportgeneratorer.'
 ],'Kept the project name and clarified framework independence.'),
 'libportmidi-dev':('Bibliotek för MIDI-in- och utmatning i realtid (utvecklingsfiler)',[
  'PortMidi är ett plattformsoberoende bibliotek för MIDI-in- och utmatning. Detta paket innehåller huvudfilerna för PortMidi och PortTime.'
 ],'Corrected the missing verb ending and development-file wording.'),
 'libsvn-perl':('Perl-bindningar för Apache Subversion',[
  'Detta är en uppsättning Perl-gränssnitt till libsvn, Apache Subversions bibliotek. De är användbara om du till exempel vill skriva ett Perl-skript som hanterar ett Subversion-arkiv eller en arbetskopia. Se paketet subversion för mer information.'
 ],'Preserved the interfaces, repository and working-copy distinction.'),
 'libtext-tabulardisplay-perl':('Perl-modul för att visa text som en formaterad tabell',[
  'Text::TabularDisplay är en Perl-modul som förenklar visningen av textdata i en tabell. Den ger kolumnbaserade utdata som visas på samma sätt som sökresultat i MySQL:s textklient.'
 ],'Clarified MySQL text monitor and column output.'),
 'lios':('Intelligent OCR-lösning för Linux',[
  'Lios har ett grafiskt gränssnitt till OCR-motorerna Cuneiform och Tesseract som underlättar OCR-bearbetning för användare med funktionsnedsättning. Det har bland annat automatisk rotation, optimering av ljusstyrka, rektangelmarkering och ljudåterkoppling.'
 ],'Replaced literal backend wording and retained accessibility features.'),
 'mdetect':('Verktyg för automatisk identifiering av musenheter',[
  'mdetect är ett verktyg för automatisk konfigurering av möss. Det används vanligen som bakände till ett mer användarvänligt gränssnitt. mdetect skriver den identifierade musenheten och protokollet (som gpm använder) till standardutmatningen. Det kan anropas så att utdata passar konfigurationsfiler för XFree86 X-servern.'
 ],'Clarified frontend/backend and standard output.'),
 'nbsdgames':('Textbaserade minispel för terminalen',[
  'Detta är en samling olika textbaserade spel med AI, 2-spelarläge, flexibel storlek på spelplanen, färg och stöd för mus, med mera.',
  'Samlingen innehåller battleship, checkers, fifteen, fisher, jewels, memoblocks, miketron, mines, muncher, pipes, rabbithole, redsquare, reversi, sos och sudoku.'
 ],'Preserved the original game names rather than translating executable names.'),
 'orthanc-webviewer':('Webbvisare för medicinska bilder i Orthanc',[
  'Orthanc Web Viewer är ett insticksprogram för Orthanc, ett lättviktigt leverantörsoberoende arkiv med REST-gränssnitt för medicinsk bildbehandling. Det utökar Orthanc med en integrerad webbvisare för DICOM-bilder.'
 ],'Clarified vendor-neutral archive and REST interface.')
}

def main():
 rows=json.loads((ROOT/'DDTP-review-workbench-ubuntu-current-signed.json').read_text())
 by_name={r['package']:r for r in rows}
 out=[]
 for name,(short,paragraphs,note) in REVIEWS.items():
  r=by_name[name]
  if not r.get('live_source_checked') or sha(r['original_short'],r['original_long'])!=r['source_sha256']:
   raise ValueError('Source evidence mismatch: '+name)
  if len(r['original_long'].split('\n .\n'))!=len(paragraphs):
   raise ValueError('Paragraph mismatch: '+name)
  long='\n .\n'.join(textwrap.fill(p,78,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in paragraphs)
  if structure_issues(r['original_long'],long):raise ValueError('Structure mismatch: '+name)
  item=dict(r,candidate_short=short,candidate_long=long,advisory_only=True,
            local_source_comparison_note=note,independent_approval=False)
  item['candidate_sha256']=candidate_sha(item)
  out.append(item)
 write_json(ROOT/'DDTP-ubuntu-curated-advisory-002.json',out)
 print('Curated',len(out),'candidates for independent review')
if __name__=='__main__':main()
