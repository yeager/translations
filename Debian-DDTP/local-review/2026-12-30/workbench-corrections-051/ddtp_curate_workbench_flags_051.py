#!/usr/bin/env python3
"""Correct recent flagged drafts against their exact English sources."""
import json
import textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_autonomous_intake import write_json
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK

ROOT=Path(__file__).resolve().parent
TEXT={
 'libtatsu0':(
  'Bibliotek för kommunikation med Apple Tatsu Signing Server',
  ['Detta bibliotek tillhandahåller funktioner för att hantera kommunikationen med Apples Tatsu Signing Server (TSS).',
   'Detta paket tillhandahåller de delade biblioteksfilerna.'],
  'Corrected the compound in the short description; TSS and shared library files match the source.'),
 'libgpgme-dev':(
  'GPGME – GnuPG Made Easy (utvecklingsfiler)',
  ['GPGME är ett omslagsbibliotek som tillhandahåller ett C-API för att komma åt vissa av GnuPG:s funktioner, såsom att kryptera, dekryptera, signera och verifiera.',
   'Paketet innehåller rubrikfiler och andra filer som behövs för att kompilera mot detta bibliotek.'],
  'Kept the GnuPG Made Easy product name and checked the C API and development files.'),
 'libkf5su-data':(
  'Översättningsfiler för kdesu',
  ['Ramverk för att hantera superanvändaråtgärder.', 'Innehåller översättningsfiler för kdesu.'],
  'Corrected the Swedish compound for superuser actions.'),
 'python3-uranium':(
  'Applikationsramverk för Cura (Python-bibliotek)',
  ['Uranium är ett Python-ramverk för att bygga program för 3D-utskrift.',
   'Det används främst av Cura.',
   'Detta paket innehåller basbiblioteket för Python 3.'],
  'Restored the project name Uranium and corrected the framework terminology.'),
 'libzlcore-data':(
  'ZLibrary plattformsoberoende utvecklingsbibliotek (stödfiler)',
  ['Detta paket innehåller stödfilerna för kärnan i ZLibrary, biblioteket som e-bokläsaren fbreader bygger på.',
   'ZLibrary är ett plattformsoberoende bibliotek för att bygga program som körs på Linux och Windows på stationära datorer samt på olika Linux-baserade handdatorer.'],
  'Removed the erroneous web-browser reference and preserved fbreader and the supported platforms.'),
}
def main():
 history=[json.loads(line) for line in (ROOT/'DDTP-workbench-semantic-results.jsonl').read_text().splitlines()]
 out=[]
 for name,(short,parts,note) in TEXT.items():
  records=[r for r in history if r['package']==name and r.get('status')=='needs_check' and r.get('item')]
  old=max(records,key=lambda r:r['timestamp'])
  item=old['item']
  assert sha(item['original_short'],item['original_long'])==item['source_sha256']
  assert candidate_sha(item)==old['candidate_sha256']
  assert not requires_scope_review(item['original_short'],item['original_long'])
  assert not RISK.search(item['original_short']+' '+item['original_long'])
  long='\n .\n'.join(textwrap.fill(p,75,initial_indent=' ',subsequent_indent=' ',break_on_hyphens=False) for p in parts)
  row=dict(item,candidate_short=short,candidate_long=long,language_checked=True,
           second_pass_checked=True,live_source_checked=True,review_stage='yeager_local',
           advisory_only=True,review_note=note)
  validate(row)
  assert not structure_issues(row['original_long'],long),name
  assert not issues(row),(name,issues(row))
  out.append(row)
 write_json(ROOT/'DDTP-ranked-curated-051.json',out)
 print('Source-compared corrections:',len(out))
if __name__=='__main__':main()
