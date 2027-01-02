#!/usr/bin/env python3
"""Prepare exact predecessor-bound corrections for three reviewed descriptions."""
import json
import re
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

ROOT = Path(__file__).resolve().parent
REPLACEMENTS = {
 'libimobiledevice-1.0-6': [
  ('kommunicerar med de inbyggda USB-protokoll som iPhone, iPad och iPod Touch använder',
   'använder Apples egna USB-protokoll för iPhone, iPad och iPod Touch')],
 'libinput10': [
  ('som användare av libinput behöver för de vanliga funktioner som förväntas',
   'som användare av libinput behöver skriva för att tillhandahålla de vanliga funktioner som slutanvändarna förväntar sig')],
 'libxcb-res0': [
  ('Enkel hantering av nya tillägg', 'Enkelt att skapa nya tillägg')],
}
NOTES = {
 'libimobiledevice-1.0-6': 'The library uses Apple native USB protocols; it does not communicate with protocols. Device names and independence from Apple libraries are preserved.',
 'libinput10': 'The source describes reducing custom input code needed by libinput consumers to provide expected functionality. Device detection, handling and event processing are preserved.',
 'libxcb-res0': 'The final bullet describes creating new extensions from machine-readable protocol descriptions, not managing existing extensions.',
}

def main():
 records, rows = current_submitted_index(ROOT)
 output = []
 for name, changes in REPLACEMENTS.items():
  old = rows[name]
  source = sha(old['original_short'],old['original_long'])
  previous = candidate_sha(old)
  assert source == old['source_sha256'] == records[name]['source_sha256']
  assert not requires_scope_review(old['original_short'],old['original_long'])
  assert not RISK.search(old['original_short']+' '+old['original_long'])
  text = old['candidate_long']
  for before, after in changes:
   pattern = r'\s+'.join(re.escape(w) for w in before.split())
   text, count = re.subn(pattern, after, text)
   if count != 1: raise ValueError('Predecessor text differs: '+name)
  import textwrap
  if name != 'libxcb-res0':
   text = '\n .\n'.join(textwrap.fill(' '.join(p.split()),79,initial_indent=' ',subsequent_indent=' ',
                break_long_words=False,break_on_hyphens=False)
                for p in re.split(r'\n[ \t]*\.[ \t]*\n',text.strip()))
  row = dict(old,candidate_long=text,previous_sha256=previous,source_sha256=source,
             description_id=records[name]['description_id'],owner='yeager',
             language_checked=True,second_pass_checked=True,live_source_checked=False,
             submitted=False,approved=False,review_note=NOTES[name])
  row['candidate_sha256'] = candidate_sha(row)
  if issues(row) or structure_issues(row['original_long'],text):
   raise ValueError('Language or structure gate: '+name)
  output.append(row)
 path = ROOT/'DDTP-live-language-corrections-006.json'
 if path.exists(): raise ValueError('Output exists')
 with path.open('x') as out:
  json.dump(output,out,ensure_ascii=False,indent=2);out.write('\n')
 print('Prepared',len(output),'source-compared corrections; live predecessor verification required')
if __name__ == '__main__': main()
