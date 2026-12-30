#!/usr/bin/env python3
"""Stage assistant source comparisons for selected workbench drafts."""
import textwrap,time,json,fcntl
from pathlib import Path
from ddtp_workbench_semantic_stage import ROOT,LOG,EVIDENCE,complete_records,stage,source_held
from ddtp_package_flags import flag
from ddtp_queue_correct_worker import candidate_sha
from ddtp_queue_correct_worker import sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

TEXT={
 'libgd-barcode-perl':('Perl-modul för att skapa streckkoder',[
  'GD::Barcode skapar bilder av streckkoder. Modulen stöder följande streckkodsformat: COOP2of5, Code39, EAN13 (JAN13), EAN8 (JAN8), IATA2of5, ITF (Interleaved2of5), Industrial2of5, Matrix2of5, NW7, QRcode, UPC-A och UPC-E.'],
  'Compared GD::Barcode and all supported barcode format identifiers, including Interleaved2of5.'),
}
for code,language in [('fa','persiska'),('is','isländska'),('th','thailändska')]:
 name='firefox-esr-l10n-'+code
 label=language.capitalize()
 TEXT[name]=(label+' språkpaket för Firefox ESR',[
  'Firefox ESR är en kraftfull, utbyggbar webbläsare med stöd för modern webbapplikationsteknik.',
  'Detta paket innehåller översättningen av Firefox ESR till '+language+'.'],
  'Compared Firefox ESR description and target language '+language+'.')

def main():
 with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  staged={r['package'] for r in json.loads(EVIDENCE.read_text())}
  latest={}
  for entry in complete_records(LOG):
   if entry.get('package') in TEXT and entry.get('item') and not entry.get('parent_sha256'):
    latest[entry['package']]=entry
  selected=[]; old=[]
  for n,(short,paras,note) in TEXT.items():
   assert n not in staged, n
   entry=latest[n]; original=entry['item']
   assert original.get('live_source_checked') and not source_held(original)
   assert sha(original['original_short'],original['original_long'])==original['source_sha256']
   assert candidate_sha(original)==entry['candidate_sha256']
   long='\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',
                break_long_words=False,break_on_hyphens=False) for p in paras)
   row=dict(original,candidate_short=short,candidate_long=long)
   validate(row)
   assert not structure_issues(row['original_long'],long) and not issues(row), n
   assert candidate_sha(row)!=candidate_sha(original)
   selected.append((row,dict(manual_note=note,compared_at=time.time())))
   old.append(original)
  stage(selected)
  for r in old:
   flag(r['package'],'manual_hold','Superseded by source-compared grammar and terminology correction',
        r['source_sha256'],candidate_sha(r))
if __name__=='__main__':main()
