#!/usr/bin/env python3
"""Compare signed Swedish variants with exact live-reviewed candidates."""
import json,time
from pathlib import Path
from ddtp_signed_published_sources import signed_pairs
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import candidate_sha
from ddtp_queue_review_corrected import canon
from ddtp_autonomous_intake import write_json
ROOT=Path(__file__).resolve().parent
NOTES={
 'libkf5wallet5':('correction','Signed text adds translation files absent from this English description. Live text omits that claim.'),
 'dash':('minor','Signed text adds lightweight and uses POSIX-anpassat; live wording uses POSIX-kompatibelt.'),
 'libblkid1':('equivalent','Both variants preserve block device identification, UUID, labels and logical names.'),
 'cron':('equivalent','Both variants preserve scheduling, mail output and the separate maintenance packages.'),
 'base-passwd':('equivalent','Signed förlagor conveys canonical master copies and preserves the file paths and update-passwd.'),
 'gzip':('equivalent','Both variants preserve GNU compression, .gz, .Z and compress.'),
 'groff-base':('correction','Signed wqn is a typo for eqn; live text preserves eqn and all other tool names.'),
 'libk5crypto3':('equivalent','Signed text preserves the Kerberos third party, V5 implementation and runtime libraries.'),
 'libsystemd-shared':('equivalent','Both variants preserve internal use, footprint and unstable API/ABI.'),
 'libpopt0':('correction','Signed text has malformed sentences and an unreadable argv clause. Live text restores argument parsing and locale data.'),
 'libpam-modules-bin':('equivalent','Signed text preserves the helper binaries and libpam-modules.'),
 'librtmp1':('correction','Signed huvudfiler mistranslates header files; live headerfiler preserves the technical term.')}
def main():
 signed=signed_pairs()
 _,current=current_submitted_index(ROOT)
 audit=json.loads((ROOT/'DDTP-assistant-chain-audit.json').read_text())
 verified={tuple(k) for k in audit['verified_keys']}
 checks=json.loads((ROOT/'DDTP-signed-exact-publication.json').read_text())
 output=[];qa=[]
 for entry in checks['rows']:
  name=entry['package'];key=tuple(entry.get(k) for k in ('package','source_sha256','candidate_sha256'))
  if name not in NOTES or entry.get('status')!='signed_other_translation' or key not in verified:continue
  row=current[name]
  if (row['source_sha256'],candidate_sha(row))!=key[1:]:continue
  variants=[signed[m] for m in entry['description_md5'] if m in signed]
  old=next((v for v in variants if canon(v['original_short'])==canon(row['original_short'])
            and canon(v['original_long'])==canon(row['original_long'])),None)
  if not old:continue
  kind,note=NOTES[name]
  output.append(dict(package=name,source_sha256=key[1],candidate_sha256=key[2],
   description_md5=old['description_md5'],assessment=kind,note=note,
   signed_short=old['candidate_short'],signed_long=old['candidate_long'],
   live_short=row['candidate_short'],live_long=row['candidate_long']))
  if kind=='correction':qa.append(dict(row,advisory_only=True))
 result=dict(release_sha256=checks['release_sha256'],checked_at=time.time(),
             scope='Signed variants with verified ordered live-public candidates',
             note='Assessments concern meaning; signed text remains different from the live candidate.',
             rows=output)
 write_json(ROOT/'DDTP-signed-variant-audit-193.json',result)
 write_json(ROOT/'DDTP-signed-variant-live-qa-193.json',qa)
 print('Compared',len(output),'signed variants;',len(qa),'live corrections to track')
if __name__=='__main__':main()
