#!/usr/bin/env python3
"""Compare desktop library drafts with current DDTP English descriptions."""
import json
import textwrap
import time
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_queue_correct_worker import sha
from ddtp_send_parallel import validate, verify_description
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

ROOT = Path(__file__).resolve().parent
TEXT = {
 'libxapp1': ('XApp-bibliotek', [
  'XApp tillhandahåller komponenter som är gemensamma för flera skrivbordsmiljöer och behövs för att skapa lösningar som fungerar över miljögränserna.',
  'Detta bibliotek används av flera XApp-program.']),
 'libbabl-0.1-0': ('Dynamiskt bibliotek för konvertering mellan pixelformat', [
  'Babl är ett dynamiskt bibliotek för konvertering mellan godtyckliga pixelformat. Det konverterar mellan de många typer av buffertar som bilder kan lagras i. Babl hanterar befintliga pixelformat och underlättar även skapandet av nya och ovanliga format.']),
 'libchromaprint1': ('Bibliotek för ljudfingeravtryck', [
  'Chromaprint är ett bibliotek för att beräkna ljudfingeravtryck som används av tjänsten Acoustid. Dess främsta syfte är att ge ljudspår en tillförlitlig identifierare.',
  'Detta paket innehåller det delade biblioteket.']),
 'tini': ('Minimal init-process för containrar', [
  'Tini är en mycket enkel init-process.',
  'Tini startar en enda barnprocess och väntar på att den avslutas. Tini är avsett att köras i en container och tar under tiden hand om zombieprocesser och vidarebefordrar signaler.']),
 'libqt6openglwidgets6': ('Qt 6-modul för OpenGL-widgetar', [
  'Qt är ett plattformsoberoende ramverk för C++-program. En av dess främsta egenskaper är det stora utbudet av widgetar som tillhandahåller vanliga funktioner för grafiska gränssnitt.',
  'Modulen QtOpenGL erbjuder klasser som gör det enkelt att använda OpenGL i Qt-program.',
  'OpenGL är ett standardiserat API för rendering av 3D-grafik. OpenGL hanterar endast 3D-rendering och ger litet eller inget stöd för programmering av grafiska gränssnitt.',
  'Modulen OpenGL Widgets tillhandahåller en widget för rendering av OpenGL-grafik.']),
}

def main():
 rows = json.loads((ROOT / 'DDTP-review-workbench-fallback-003.json').read_text())
 out = []
 for row in rows:
  name = row['package']
  if name not in TEXT:
   continue
  source = row['original_short'] + ' ' + row['original_long']
  if requires_scope_review(row['original_short'], row['original_long']) or RISK.search(source):
   print(name, 'scope deferred', flush=True)
   continue
  assert sha(row['original_short'], row['original_long']) == row['source_sha256']
  try:
   desc, published = verify_description(dict(row, description_id=None), delay=10, with_publication=True)
  except (OSError, RuntimeError) as exc:
   print(name, 'deferred', str(exc)[:100], flush=True)
   continue
  if published:
   print(name, 'already published', flush=True)
   continue
  short, paragraphs = TEXT[name]
  long = '\n .\n'.join(textwrap.fill(p, 75, initial_indent=' ', subsequent_indent=' ', break_long_words=False, break_on_hyphens=False) for p in paragraphs)
  item = dict(row, description_id=desc, candidate_short=short, candidate_long=long,
   live_source_checked=True, language_checked=True, second_pass_checked=True,
   review_stage='yeager_local', checked_at=time.time(),
   review_note='Assistant compared each sentence and technical names with the current English DDTP source.')
  validate(item)
  assert not structure_issues(row['original_long'], long), name
  assert not issues(item), name
  out.append(item)
  print(name, 'source checked', flush=True)
 if out:
  path = ROOT / 'DDTP-ranked-curated-desktop-086.json'
  if path.exists():
   raise FileExistsError(path)
  write_json(path, out)

if __name__ == '__main__':
 main()
