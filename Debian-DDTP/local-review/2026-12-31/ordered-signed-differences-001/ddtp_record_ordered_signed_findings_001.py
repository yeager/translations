#!/usr/bin/env python3
"""Record reviewed signed differences without changing published translations."""
import json
from pathlib import Path
from ddtp_autonomous_intake import write_json
R=Path(__file__).resolve().parent
NOTES={
 'libp11-kit-dev':('equivalent','Both preserve module coordination and development headers.'),
 'libk5crypto3':('equivalent','Both preserve the Kerberos reference implementation and library scope.'),
 'libkf5wallet5':('candidate_preferred','Signed text adds a framework data-file statement absent from the source.'),
 'libpam-modules-bin':('equivalent','Both describe helper binaries for the standard PAM modules.'),
 'libpsl-dev':('equivalent','Both preserve the Public Suffix List use and development files.'),
 'librtmp1':('equivalent','Both describe stream saving and the shared libraries.'),
 'libssh2-1-dev':('equivalent','Both preserve the supported sessions and development files.'),
 'libxfixes-dev':('equivalent','Both preserve extension functions, URLs and development headers.'),
 'libxi-dev':('candidate_preferred','Candidate explicitly preserves both addition and removal of devices.'),
 'groff-base':('signed_error','Signed text says wqn for source eqn and contains agreement errors.'),
 'libpopt0':('signed_error','Signed text contains broken words and sentence structure.'),
 'qml-module-org-kde-kirigami2':('candidate_preferred','Candidate uses natural wording for Human Interface Guidelines.'),
 'libepoxy-dev':('candidate_preferred','Signed text omits the small amount of knowledge required.'),
 'libfontbox-java':('candidate_preferred','Signed text adds a version statement absent from the source.'),
 'libpulse-dev':('equivalent','Both convey the sound server and development library description.'),
 'libyaml-dev':('equivalent','Header terminology differs but meaning is preserved.'),
 'base-passwd':('equivalent','Both describe the master files and synchronization tool.'),
 'cron':('equivalent','Both preserve scheduling, mail and maintenance scope.'),
 'dash':('candidate_preferred','Candidate uses the conventional POSIX-kompatibelt spelling.'),
 'gzip':('equivalent','Both preserve the compression formats and tool purpose.'),
 'libblkid1':('equivalent','Both describe logical identification of block devices.'),
 'libsystemd-shared':('equivalent','Both preserve the internal ABI and API limitations.'),
 'libwayland-dev':('equivalent','Development header wording differs without changing meaning.'),
}
data=json.loads((R/'DDTP-ordered-signed-differences-001.json').read_text())
reviewed=[]; pending=[]
for row in data['rows']:
 n=row['package']
 if n not in NOTES:
  pending.append(n);continue
 status,note=NOTES[n]
 reviewed.append(dict(row,assessment=status,review_note=note,
    candidate_short=row['candidate_short'],candidate_long=row['candidate_long']))
write_json(R/'DDTP-ordered-signed-findings-001.json',dict(
 release_sha256=data['release_sha256'],reviewed=reviewed,pending=pending,
 scope='Local comparison of signed alternatives. No public edits or independent approvals asserted.'))
batch=[{k:r[k] for k in ('package','source_sha256','candidate_short','candidate_long',
                         'original_short','original_long','candidate_sha256')}
       for r in reviewed if r['assessment']=='signed_error']
for row in batch:
 row['advisory_only']=True
write_json(R/'DDTP-ordered-signed-error-qa-001.json',batch)
print('Reviewed',len(reviewed),'pending',len(pending),'signed errors',len(batch))
