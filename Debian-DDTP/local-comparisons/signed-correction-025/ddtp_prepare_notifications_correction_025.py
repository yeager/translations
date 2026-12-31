#!/usr/bin/env python3
"""Prepare a source-bound correction of an extra paragraph."""
import hashlib
import json
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha,sha
from ddtp_local_workbench import parts
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_content_scope import requires_scope_review

ROOT=Path(__file__).resolve().parent
RELEASE='2183ecb654098fa500d1dfd3ceba3b7d10cd3a0f4d7fac8e30d56ebba9d0f018'
NAME='libkf5notifications5'
SOURCE='9a9df098ec18f7d75152a6688fbff7dfa8d6da9b7d1a95d6bae8f812988c4f50'

def main():
 inventory='DDTP-signed-qa-inventory-015.json'
 raw=(ROOT/'.ddtp-signed-qa'/RELEASE/inventory).read_bytes()
 old=next(r for r in json.loads(raw) if r['package']==NAME)
 if sha(old['original_short'],old['original_long'])!=SOURCE or old['source_sha256']!=SOURCE:
  raise ValueError('Source changed')
 paragraphs=parts(old['candidate_long'])
 if len(parts(old['original_long']))!=1 or len(paragraphs)!=2 or paragraphs[1].strip()!='Detta paket innehåller översättningarna.':
  raise ValueError('Unexpected paragraph inventory')
 row=dict(old,candidate_short='Ramverk för skrivbordsaviseringar',
  candidate_long=' KNotification används för att meddela användaren om en händelse. Det\n omfattar återkoppling och bestående händelser.',
  language_checked=True,second_pass_checked=False,advisory_only=True,signed_source_checked=True,
  release_sha256=RELEASE,signed_previous_sha256=candidate_sha(old),previous_sha256=candidate_sha(old),
  signed_inventory=inventory,signed_inventory_sha256=hashlib.sha256(raw).hexdigest(),
  review_note='Compared the complete English and Swedish text. Removed the unsupported package-contents paragraph and retained the notification and persistence meanings.')
 validate(row)
 if requires_scope_review(row['original_short'],row['original_long']) or structure_issues(row['original_long'],row['candidate_long']):
  raise ValueError('Scope or structure requires review')
 out=ROOT/'DDTP-signed-qa-fixes-025.json'
 with out.open('x') as stream:json.dump([row],stream,ensure_ascii=False,indent=2);stream.write('\n')
 print(out.name)

if __name__=='__main__':main()
