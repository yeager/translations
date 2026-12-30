#!/usr/bin/env python3
"""Adjudicate two signed-source comparison findings and prepare the needed fix."""
import hashlib,json,time
from pathlib import Path
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_autonomous_intake import write_json
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
ROOT=Path(__file__).resolve().parent

def main():
 status=json.loads((ROOT/'DDTP-signed-qa-status.json').read_text())
 release=status['release_sha256']
 folder=ROOT/'.ddtp-signed-qa'/release
 findings=[json.loads(s) for s in (ROOT/'DDTP-signed-semantic-checks.jsonl').read_text().splitlines()]
 latest={r['package']:r for r in findings if r['release_sha256']==release}
 inventory=folder/'DDTP-signed-qa-inventory-000.json'
 raw=inventory.read_bytes()
 report=json.loads(inventory.with_name(inventory.stem+'-alla-granskningar.json').read_text())
 assert report['batch_sha256']==hashlib.sha256(raw).hexdigest()
 rows={r['package']:r for r in json.loads(raw)}
 for name in ('libcom-err2','libsystemd-shared'):
  row=rows[name]; finding=latest[name]
  assert finding['status']=='needs_check'
  assert finding['source_sha256']==sha(row['original_short'],row['original_long'])
  assert finding['candidate_sha256']==candidate_sha(row)
 old=rows['libcom-err2']
 fixed=dict(old,candidate_short='Bibliotek för gemensamma felbeskrivningar',
  candidate_long=(' libcomerr är ett försök att tillhandahålla en gemensam\n'
                  ' felhanteringsmekanism för att hantera den vanligaste typen av felkoder\n'
                  ' utan de problem som förekommer i vanligt använda mekanismer.'),
  signed_previous_sha256=candidate_sha(old),previous_sha256=candidate_sha(old),
  signed_inventory=inventory.name,signed_inventory_sha256=hashlib.sha256(raw).hexdigest(),
  release_sha256=release,advisory_only=True,language_checked=True,second_pass_checked=False,
  review_note='Assistant source comparison corrected the grammar and meaning of the error-handling description.')
 validate(fixed)
 assert not structure_issues(old['original_long'],fixed['candidate_long']) and not issues(fixed)
 output=ROOT/'DDTP-signed-qa-fixes-013.json'
 if output.exists(): raise ValueError('Output exists')
 write_json(output,[fixed])
 row=rows['libsystemd-shared']
 assert row['candidate_short']=='systemds interna delade bibliotek'
 decision=dict(package=row['package'],release_sha256=release,source_sha256=row['source_sha256'],
  candidate_sha256=candidate_sha(row),status='source_equivalent',
  note='The Swedish short description preserves systemd, internal/private and shared. The long description preserves the API/ABI instability.',
  method='assistant_source_comparison',timestamp=time.time())
 with (ROOT/'DDTP-signed-semantic-adjudications.jsonl').open('a') as f:
  f.write(json.dumps(decision,ensure_ascii=False)+'\n')
 print('Prepared libcom-err2 correction and adjudicated libsystemd-shared.')
if __name__=='__main__':main()
