#!/usr/bin/env python3
"""Read exact current revisions separately after the priority-459 correction."""
import json
import time
from pathlib import Path
from ddtp_queue_correct_worker import dc, sha, candidate_sha, append
from ddtp_queue_review_corrected import canon, queue_item

ROOT = Path(__file__).resolve().parent
EXPECTED = {
 'libtwolame0': ('Kodningsbibliotek för MPEG Audio Layer 2', """TwoLAME är en optimerad kodare för MPEG Audio Layer 2. Den bygger på
 tooLAME av Mike Cheng, som i sin tur bygger på ISO:s dist10-kod och delar
 av LAME.
 .
 TwoLAME stöder inte kodning i MPEG Audio Layer 3 (MP3) på grund av
 patentfrågor kring MP3.
 .
 Eftersom de flesta MPEG Audio-spelare kan spela filer i lager 2 (MP2)
 fungerar TwoLAME dock mycket bra som en direkt ersättning för LAME och
 andra kodare för lager 3.
 .
 Det här paketet innehåller det delade biblioteket.""",
 'The live Swedish preserves the encoder, its origins, MP3 limitation, replacement and shared library.'),
 'libfwupd3': ('Bibliotek för demonen för firmwareuppdatering', """fwupd är en demon som låter program i användarsessionen uppdatera enheters
 firmware. Du kan visa och tillämpa uppdateringar med en grafisk
 programhanterare som GNOME Software, med kommandoradsverktyget eller direkt
 via systemets D-Bus-gränssnitt. Firmwareuppdateringar stöds för flera olika
 tekniker. Se <https://github.com/fwupd/fwupd> för mer information.
 .
 Detta paket innehåller biblioteket som används av demonen.""",
 'The live Swedish preserves the daemon, all three update interfaces, supported technologies and library.'),
}


def main():
 rows = {r['package']: r for r in json.loads((ROOT/'DDTP-targeted-live-priority-459.json').read_text())}
 dc._XDG = Path.home()/'.config/ddtp-translate/accounts/malin'
 client = dc.DDTSSClient('sv')
 if not client.is_logged_in('malin'):
  raise RuntimeError('Malin session unavailable')
 for name in ('libtwolame0', 'libfwupd3', 'libportal1'):
  row = rows[name]
  q = queue_item(client, name)
  if not q:
   print(name, 'not pending', flush=True); continue
  page = client.get_review_page(name)
  source = sha(page['short_orig'], page['long_orig'])
  if name in EXPECTED:
   short, long, note = EXPECTED[name]
  else:
   short, long = row['candidate_short'], row['candidate_long']
   note = 'The live Swedish preserves the GIO APIs, D-Bus interfaces, runtime use, testing, reference and non-GUI shared library.'
  if (page['owner'] != 'yeager' or source != row['source_sha256']
      or canon(page['short_trans']) != canon(short) or canon(page['long_trans']) != canon(long)):
   print(name, 'revision changed; deferred', flush=True); continue
  candidate = sha(page['short_trans'], page['long_trans'])
  log = ROOT/'DDTP-postsave-malin-assistant-checks.jsonl'
  history = [json.loads(l) for l in log.read_text().splitlines()] if log.exists() else []
  if not any((r.get('package'),r.get('source_sha256'),r.get('candidate_sha256'),r.get('status'))
             == (name,source,candidate,'equivalent') for r in history):
   append(log, dict(package=name,source_sha256=source,candidate_sha256=candidate,
       method='assistant_manual_source_comparison',account_session='malin',
       status='equivalent',note=note+' No vote cast.',timestamp=time.time()))
  print(name, 'separate source comparison recorded', flush=True)
  time.sleep(15)


if __name__ == '__main__':
 main()
