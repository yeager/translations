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
 'libqt5qmlmodels5': ('Qt 5-bibliotek för QML-modeller', [
  'Qt är ett plattformsoberoende ramverk för C++-program. En av dess främsta egenskaper är det stora utbudet av widgetar som tillhandahåller standardfunktioner för grafiska användargränssnitt (GUI).',
  'Detta paket innehåller stödbiblioteket för Qt QML-modeller.']),
 'libtumbler-1-0t64': ('Bibliotek för Tumbler, en D-Bus-tjänst för miniatyrbilder', [
  'Tumbler är en D-Bus-tjänst som låter program begära miniatyrbilder för olika URI-scheman och MIME-typer. Den implementerar D-Bus-specifikationen för hantering av miniatyrbilder som beskrivs på http://live.gnome.org/ThumbnailerSpec.',
  'Detta paket innehåller det delade biblioteket.']),
 'libgirepository-2.0-0': ('GLib-körningsbibliotek för GObject-introspektionsdata', [
  'GLib är ett bibliotek som innehåller många användbara C-rutiner för bland annat träd, hashvärden, listor och strängar. Det är ett allmänt användbart C-bibliotek som används av projekt som GTK+, GIMP och GNOME.',
  'Detta paket innehåller det delade bibliotek som språkbindningar som PyGObject och gjs använder för att anropa GObject-metoder.']),
 'libgtkmm-4.0-0': ('C++-omslag för GTK4 (delade bibliotek)', [
  'Gtkmm är ett C++-gränssnitt för det populära biblioteket för grafiska användargränssnitt GTK 4, API-version 4.0. Gtkmm ger C++-programmerare ett praktiskt gränssnitt för att skapa grafiska användargränssnitt med GTK:s flexibla objektorienterade ramverk. Bland funktionerna finns typsäkra återanrop, widgetar som kan utökas genom arv och över 180 klasser som fritt kan kombineras för att snabbt skapa komplexa användargränssnitt.',
  'Detta paket innehåller delade bibliotek.']),
 'libkf5guiaddons-data': ('Ytterligare komponenter för QtGui', [
  'Qt-widgetar för färger, typsnitt och text.',
  'Detta paket innehåller datafilerna.']),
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
  path = ROOT / 'DDTP-ranked-curated-desktop-088.json'
  if path.exists():
   raise FileExistsError(path)
  write_json(path, out)

if __name__ == '__main__':
 main()
