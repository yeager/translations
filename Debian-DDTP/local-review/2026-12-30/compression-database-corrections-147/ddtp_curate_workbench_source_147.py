#!/usr/bin/env python3
"""Source-compared corrections for common compression and database libraries."""
import fcntl
import json
import textwrap
import time
from ddtp_workbench_semantic_stage import ROOT, LOG, complete_records, stage, source_held
from ddtp_package_flags import flag
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_current_submitted_revisions import current_submitted_index

TEXT = {
 'libzstd1': ('Snabb förlustfri komprimeringsalgoritm', [
  'Zstd, en förkortning av Zstandard, är en snabb förlustfri komprimeringsalgoritm avsedd för komprimering i realtid med en komprimeringsgrad i nivå med zlib.',
  'Detta paket innehåller det delade biblioteket.'],
  'Compared real-time use, compression ratio and shared library.'),
 'libsqlite3-0': ('Delat bibliotek för SQLite 3', [
  'SQLite är ett C-bibliotek som implementerar en SQL-databasmotor. Program som länkar till SQLite-biblioteket kan komma åt en SQL-databas utan att köra en separat RDBMS-process.'],
  'Compared C library, SQL engine and separate process requirement.'),
 'liblzma5': ('Komprimeringsbibliotek för XZ-formatet', [
  'XZ är efterföljaren till komprimeringsformatet Lempel-Ziv/Markov-chain Algorithm, som erbjuder kraftfull komprimering med hög minnesförbrukning, ofta bättre än bzip2, samt snabb och enkel dekomprimering.',
  'Det inbyggda formatet i liblzma är XZ. Biblioteket stöder även råa strömmar utan huvud och det äldre LZMA-format som används av lzma. För 7-Zips närbesläktade format ska paketet p7zip användas i stället.'],
  'Compared XZ, raw streams, LZMA and the separate p7zip recommendation.')
}

def main():
 with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock, fcntl.LOCK_EX)
  receipts,_ = current_submitted_index(ROOT)
  assert not any(n in receipts for n in TEXT), 'Owner correction required'
  latest={}
  for entry in complete_records(LOG):
   if entry.get('package') in TEXT and entry.get('item') and not entry.get('parent_sha256'):
    latest[entry['package']]=entry
  selected=[]
  for name,(short,paras,note) in TEXT.items():
   entry=latest[name]; old=entry['item']
   assert old.get('live_source_checked') and not source_held(old)
   assert sha(old['original_short'],old['original_long'])==old['source_sha256']
   assert candidate_sha(old)==entry['candidate_sha256']
   long='\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',
                break_long_words=False,break_on_hyphens=False) for p in paras)
   row=dict(old,candidate_short=short,candidate_long=long)
   validate(row)
   assert not structure_issues(row['original_long'],long) and not issues(row), name
   assert candidate_sha(row)!=candidate_sha(old)
   selected.append((row,dict(manual_note=note,compared_at=time.time())))
  for name in TEXT:
   old=latest[name]['item']
   flag(name,'manual_hold','Superseded source-compared grammar and terminology',
        old['source_sha256'],candidate_sha(old))
  stage(selected)
if __name__=='__main__':main()
