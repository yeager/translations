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
 'ruby-net-sftp': ('Ruby-implementation av SFTP-protokollet', [
  'Net::SFTP är en implementation av SFTP-protokollet helt i Ruby, närmare bestämt version 1 till 6. Det rör sig om Secure File Transfer Protocol, som vanligen körs över en SSH-anslutning och inte har något med FTP-protokollet att göra.'],
  'Compared SFTP versions, Ruby implementation and distinction from FTP.'),
 'python3-capstone': ('Lätt ramverk för disassemblering på flera arkitekturer – Python-bindningar', [
  'Capstone är ett lätt ramverk för disassemblering på flera plattformar och arkitekturer.',
  'Detta är bindningarna för Python 3.'],
  'Compared platform and architecture support and Python version.'),
 'r-cran-webshot': ('Ta skärmbilder av webbsidor', [
  'Tar skärmbilder av webbsidor, däribland Shiny-applikationer och R Markdown-dokument.'],
  'Compared web pages, Shiny applications and R Markdown documents.'),
 'erlang-p1-eimp': ('Erlang-bibliotek för bildbearbetning', [
  'Biblioteket är ett Erlang-program för bildbearbetning med hjälp av externa C-bibliotek. Det stöder för närvarande konvertering mellan WebP, JPEG och PNG. Det används av ejabberd.'],
  'Compared external C libraries, supported formats and ejabberd.'),
 'r-cran-truncnorm': ('Trunkerad normalfördelning för GNU R', [
  'Detta GNU R-paket tillhandahåller r/d/p/q-funktioner för den trunkerade normalfördelningen.'],
  'Compared distribution and function names.')
}

def main():
 with (ROOT/'.ddtp-workbench-stage.lock').open('a') as stage_lock, \
      (ROOT/'.ddtp-archive-yeager-submit.lock').open('a') as submit_lock:
  fcntl.flock(stage_lock, fcntl.LOCK_EX)
  fcntl.flock(submit_lock, fcntl.LOCK_EX)
  receipts,_ = current_submitted_index(ROOT)
  originals={r['package']:r for r in json.loads((ROOT/'DDTP-archive-yeager-reviewed-572.json').read_text())}
  selected=[]
  for name,(short,paras,note) in TEXT.items():
   if name in receipts:
    print(name,'already submitted; correction requires live reconciliation')
    continue
   old=originals[name]
   assert old.get('live_source_checked') and not source_held(old)
   assert sha(old['original_short'],old['original_long'])==old['source_sha256']
   long='\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',
                break_long_words=False,break_on_hyphens=False) for p in paras)
   row=dict(old,candidate_short=short,candidate_long=long)
   validate(row)
   assert not structure_issues(row['original_long'],long) and not issues(row), name
   assert candidate_sha(row)!=candidate_sha(old)
   selected.append((row,dict(manual_note=note,compared_at=time.time())))
  for row,_ in selected:
   old=originals[row['package']]
   flag(row['package'],'manual_hold','Superseded by source-compared grammar and terminology correction',
        old['source_sha256'],candidate_sha(old))
  stage(selected)
if __name__=='__main__':main()
