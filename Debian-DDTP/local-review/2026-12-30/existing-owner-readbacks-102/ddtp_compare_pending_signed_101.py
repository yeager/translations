#!/usr/bin/env python3
"""Compare already-pending Swedish alternatives with signed English sources."""
import json
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
ROOT=Path(__file__).resolve().parent
NOTES={
 'libkf5wallet5':'The interface to KWallet and desktop-wide password storage are retained.',
 'clamav-freshclam':'The toolkit components, library and update scripts are retained. The unrelated account paragraph is absent.',
 'aptitude':'Package-manager features and the humorous final paragraph are retained. The unrelated data-files paragraph is absent.',
 'libkf6unitconversion6':'The library converts values between measurement units. The unrelated translations paragraph is absent.',
 'libfontbox-java':'The Java FontBox tool and low-level font information are retained. The unsupported version paragraph is absent.',
}
def main():
 proposals={r['package']:r for r in json.loads((ROOT/'DDTP-signed-qa-fixes-016.json').read_text())}
 audit=json.loads((ROOT/'DDTP-signed-pending-audit-100.json').read_text())
 out=[]
 for a in audit:
  name=a['package']; r=proposals[name]
  assert a.get('source_matches') and a.get('owner')=='yeager'
  row=dict(r,candidate_short=a['live_short'],candidate_long=a['live_long'],
    language_checked=True,second_pass_checked=False,advisory_only=True,
    review_note=NOTES[name],live_pending_checked_at=a['checked_at'])
  assert candidate_sha(row)==a['live_candidate_sha256']
  assert not structure_issues(row['original_long'],row['candidate_long'])
  assert not issues(row)
  out.append(row)
 path=ROOT/'DDTP-pending-source-comparison-101.json'
 if path.exists():raise FileExistsError(path)
 path.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
 print('Compared existing pending alternatives:',len(out))
if __name__=='__main__':main()
