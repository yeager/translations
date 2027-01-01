#!/usr/bin/env python3
"""Prepare corrections for extra paragraphs in signed Swedish descriptions."""
import hashlib
import json
import re
from pathlib import Path
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK

ROOT=Path(__file__).resolve().parent
REMOVE={
 'libkf6unitconversion6':'Detta paket innehåller översättningarna.',
 'libkf5parts5':'Detta paket innehåller datafilerna.',
 'libkf5notifyconfig5':'Detta paket innehåller datafilerna.',
 'libkf5newstuff5':'Detta paket innehåller datafilerna.',
 'libkf5notifications5':'Detta paket innehåller översättningarna.',
 'gcc-17':'Detta är ett beroendepaket som tillhandahåller standardversionen av GNU:s C-korskompilator för amd64-arkitekturen.',
 'php8.6-imagick':'Detta är ett tomt paket som beror på standardversionen av PHP.',
 'clamav-doc':'Det här paketet hanterar främst systemkontot clamav. Det är knappast användbart utan paketet clamav eller clamav-daemon.',
 'clamav-freshclam':'Det här paketet hanterar främst systemkontot clamav. Det är knappast användbart utan paketet clamav eller clamav-daemon.',
 'aptitude':'Detta paket innehåller datafilerna och översättningarna som används av aptitude.',
}
SEP=r'\n[ \t]*\.[ \t]*\n'

def main():
 release=json.loads((ROOT/'DDTP-signed-qa-status.json').read_text())['release_sha256']
 out=[]
 for inv in sorted((ROOT/'.ddtp-signed-qa'/release).glob('DDTP-signed-qa-inventory-???.json')):
  raw=inv.read_bytes()
  for old in json.loads(raw):
   name=old['package']
   if name not in REMOVE:continue
   assert sha(old['original_short'],old['original_long'])==old['source_sha256']
   if requires_scope_review(old['original_short'],old['original_long']) or RISK.search(old['original_short']+' '+old['original_long']):
    print(name,'scope held');continue
   parts=re.split(SEP,old['candidate_long'].strip('\n'))
   matches=[i for i,p in enumerate(parts) if ' '.join(p.split())==REMOVE[name]]
   if len(matches)!=1:raise ValueError('Unexpected paragraph '+name)
   del parts[matches[0]]
   long='\n .\n'.join(parts)
   row=dict(old,candidate_long=long,signed_previous_sha256=candidate_sha(old),
       previous_sha256=candidate_sha(old),signed_inventory=inv.name,
       signed_inventory_sha256=hashlib.sha256(raw).hexdigest(),release_sha256=release,
       advisory_only=True,language_checked=True,second_pass_checked=False,
       review_note='Removed an extra paragraph absent from the English source.')
   validate(row)
   if structure_issues(row['original_long'],long) or issues(row):
    print(name,'additional checks required');continue
   out.append(row)
 with (ROOT/'DDTP-signed-qa-fixes-035.json').open('x') as f:
  json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
 print('Prepared',len(out),'corrections')

if __name__=='__main__':main()
