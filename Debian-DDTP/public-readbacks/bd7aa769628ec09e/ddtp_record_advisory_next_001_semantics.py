#!/usr/bin/env python3
"""Record separate source comparisons for the next ranked read-only batch."""
import hashlib,json,time
from pathlib import Path
from ddtp_queue_correct_worker import sha
ROOT=Path(__file__).resolve().parent
NOTES={
 'libpcap0.8t64':('no_change_needed','The public text retains portable low-level monitoring, statistics/security/debugging, differing system APIs, portability and avoiding system-dependent capture modules.'),
 'libkscreenlocker6':('no_change_needed','The public text retains KDE configuration, PAM password checks for unlocking, application transparency, supported systems and URL, and library files.'),
 'open-iscsi':('no_change_needed','The public text retains RFC3720, transport and platform independence, kernel/user-space split, GPL, data path and all three modules, control-plane functions, iscsid and iscsiadm.'),
 'vlc-bin':('no_change_needed','The public text retains VLC, all media formats, discs, podcasts and network streams, and the executable files.'),
 'libxfce4windowing-0-0':('no_change_needed','The public text retains the abstraction of screens, toplevel windows and workspaces independently of the windowing system.'),
 'libvlc-bin':('no_change_needed','The public text retains the VLC media formats and network streams, and explicitly names vlc-cache-gen.'),
 'libgpod4t64':('optional_clarification','The public text retains access to iPod contents, retrieval, modification and saving, and the shared library. Förenkla åtkomsten is less precise than abstract access; abstrahera åtkomsten could preserve that technical distinction.'),
 'libyajl2':('no_change_needed','The public text retains a small fast JSON library, incremental parsing from streams and representation left to higher-level code.'),
 'libsdl2-2.0-0':('no_change_needed','The public text retains low-level portable framebuffer/audio/input access, SDL 2 binary compatibility over SDL 3, replacement of classic SDL 2 and advice for new code.'),
 'libvirt-daemon-lock':('no_change_needed','The public text retains the stable hypervisor API, modular optional drivers, language bindings, virtualization solutions and virtlockd storage locking.'),
 'python3-reportbug':('optional_clarification','The public text retains the reportbug tool and reusable Python modules. Felspårningssystem is more precise for bug tracking than felrapporteringssystem; consider clarifying this terminology.'),
 'libnet-http-perl':('no_change_needed','The public text retains low-level HTTP client and server connection, RFC 2616, HTTP versions, IO::Socket::INET inheritance and the direct socket warning.'),
 'libqt5texttospeech5':('no_change_needed','The public text retains text-to-speech, speech recognition and QtSpeech libraries.'),
 'python3-lazr.restfulclient':('no_change_needed','The public text retains a programmable client for shared lazr.rest service features, additional functionality over wadllib and Python 3.'),
 'libtimedate-perl':('no_change_needed','The public text retains Perl date/time manipulation, absolute date parsing across formats and languages, Date::Format and Time::Zone.'),
}
def main():
 raw=(ROOT/'DDTP-advisory-next-public-observations-001.jsonl').read_bytes()
 rows=[json.loads(l) for l in raw.splitlines() if l.strip()]
 if {r['package'] for r in rows}!=set(NOTES):raise ValueError('Observation set changed')
 results=[]
 for r in rows:
  if sha(*r['expected_english'])!=r['source_sha256'] or sha(*r['proposed_swedish'])!=r['candidate_sha256']:
   raise ValueError(r['package']+': hash mismatch')
  status,note=NOTES[r['package']]
  attempt=next((x for x in r.get('attempts',[]) if x['description_id']==r.get('matched_description_id')),None)
  if not (attempt and attempt.get('swedish')):raise ValueError(r['package']+': no matched public Swedish')
  results.append(dict(package=r['package'],popcon_rank=r['popcon_rank'],source_sha256=r['source_sha256'],
   candidate_sha256=r['candidate_sha256'],description_id=r['matched_description_id'],
   public_html_sha256=attempt['html_sha256'],observed_at=attempt['observed_at'],
   observation_file_sha256=hashlib.sha256(raw).hexdigest(),
   method='assistant_separate_public_source_comparison',status=status,note=note,
   compared_at=time.time(),owner_observed=None,approval_observed=None,ddtss_action=False))
 out=ROOT/'DDTP-advisory-next-semantic-findings-001.json'
 out.write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
 print(out.name,len(results),hashlib.sha256(out.read_bytes()).hexdigest())
if __name__=='__main__':main()
