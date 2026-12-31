#!/usr/bin/env python3
"""Curate selected Ubuntu matches against the cached signed Debian source."""
import json,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_autonomous_intake import write_json
from ddtp_structure_gate import structure_issues
ROOT=Path(__file__).resolve().parent
REVIEWS={
 'libunivocity-parsers-java':('Syntaxanalysatorer för CSV, TSV och filer med fast fältbredd',[
  'univocity-parsers är en samling mycket snabba och tillförlitliga syntaxanalysatorer för Java. Den erbjuder ett enhetligt gränssnitt för olika filformat och ett stabilt ramverk för att utveckla nya syntaxanalysatorer.'
 ],'Clarified parsers and fixed-width fields.'),
 'plasma-gmailfeed':('Plasmoid som visar ditt Gmail-flöde med aviseringar',[
  'Gmail Feed är en lättviktig plasmoid för Plasma 6. Den visar en lista över olästa meddelanden i din Gmail-inkorg och aviserar när nya meddelanden kommer.',
  'I princip är det ett xbiff som använder ett Atom-flöde i stället för POP3 eller IMAP. För närvarande stöder det enbart Gmail och kan inte begränsa flödet till etiketter eller avdelningar som Primärt, Socialt, Kampanjer eller Forum.'
 ],'Preserved Atom, POP3/IMAP and the limitation on Gmail categories.'),
 'xpat2':('Allmänt patiensspel för X11',[
  'xpat2 är ett allmänt patiensspel som kan användas med olika regeluppsättningar. Det känner till reglerna för det välkända spelet Spider, liksom Klondike och andra.',
  'Programmet kan vara svårt att starta om du har en 8-bitars eller monokrom skärm.'
 ],'Replaced literal patience wording with Swedish patiensspel.'),
 'libtingea0':('C-biblioteket libtingea för MCL och zoem',[
  'cimfomfa tillhandahåller abstraktioner för minneshantering, I/O, associativa arrayer, strängar, heapar och en del annat. Det används av både MCL, en klusteralgoritm för grafer, och zoem, ett makro-/DSL-språk.',
  'Detta paket innehåller de körningsfiler som behövs för att köra program som använder cimfomfas libtingea.'
 ],'Clarified runtime files and kept the library and language names.')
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
 write_json(ROOT/'DDTP-ubuntu-curated-advisory-001.json',out)
 print('Curated',len(out),'candidates for independent review')
if __name__=='__main__':main()
