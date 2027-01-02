#!/usr/bin/env python3
"""Bind separate source comparisons to the read-only public observations."""
import hashlib,json,time
from pathlib import Path
from ddtp_queue_correct_worker import sha
ROOT=Path(__file__).resolve().parent
NOTES={
 'system-config-printer-common':('no_change_needed','The public Swedish retains the Python/GTK+ GUI, local and remote CUPS printing configuration, comparison with the web administration tool, desktop integration, backend and translation files. The draft mainly changes phrasing.'),
 'xserver-xorg-video-amdgpu':('no_change_needed','The public text retains the AMD Radeon driver name, all listed chip families, the X.Org URL and the xf86-video-amdgpu build module.'),
 'libsort-naturally-perl':('no_change_needed','The public text retains nsort and ncmp, natural sorting, numeric comparison of numeric substrings and lexical comparison of other word characters.'),
 'qml6-module-org-kde-kirigamiaddons-formcard':('source_inconsistency','The English names treeview in the first sentence and formcard utilities in the second. The Swedish preserves both names. Verify the upstream source before proposing a terminology change.'),
 'dolphin':('no_change_needed','The public text retains navigation and file operations, customizable sidebars, breadcrumb navigation, per-folder views, split views, terminal, network transparency, undo/redo and ratings/comments/tags.'),
 'ibus-gtk3':('no_change_needed','The public text retains the Linux input framework, user interface, developer assistance and GTK3 input-method module.'),
 'libkf6pty-data':('no_change_needed','The public text retains opening/closing pseudo-TTY pairs, controlling terminal assignment, utmp registration, terminal attributes and translations.'),
 'kde-style-breeze-data':('no_change_needed','The public text retains the default Plasma widget style, architecture-independent data and Breeze theme module membership.'),
 'libkleo-data':('no_change_needed','The public text retains libkleo data files, Kleopatra and other KDE components using certificate-based cryptography, and KDE PIM membership.'),
 'libkpim6mimetreeparser6':('unverified','The current public package listing returned no description ID. The draft cannot be compared to live Swedish.'),
 'light-locker':('no_change_needed','The public text retains simple, sensible and secure defaults, desktop integration without desktop-specific dependencies, and locking/unlocking via lightdm and logind/systemd.'),
 'ruby-ruby2-keywords':('no_change_needed','The public Swedish is canonically identical to the proposal and retains the empty Ruby 2.7 compatibility method and Ruby 3 no-op behavior.'),
 'python3-typing-extensions':('no_change_needed','The public text retains both purposes, older Python support, experimental PEPs, mypy/pyright treatment, equivalent typing objects and the Python 3 library.'),
 'libkf5config-data':('optional_clarification','The public text retains both KConfig components, XML generation, kiosk locking, widget initialization and configuration updates. Repeating automatiskt before förmedlar would make the source’s second automatically explicit; this is a minor clarity proposal, not a confirmed missing feature.'),
 'libencode-locale-perl':('unverified','The exact English description was found, but the public page exposed no Swedish field. No claim about live Swedish or approval is made.'),
 'libtbb12':('no_change_needed','The public text retains multicore performance, higher-level task parallelism, platform/thread abstraction, scalability, the i386 Pentium 4 restriction and TBB runtime files.'),
}
def main():
 raw=(ROOT/'DDTP-advisory-200-202-public-observations.jsonl').read_bytes()
 rows=[json.loads(l) for l in raw.splitlines() if l.strip()]
 if {r['package'] for r in rows}!=set(NOTES):raise ValueError('Observation set changed')
 results=[]
 for r in rows:
  if sha(*r['expected_english'])!=r['source_sha256'] or sha(*r['proposed_swedish'])!=r['candidate_sha256']:
   raise ValueError(r['package']+': hash mismatch')
  status,note=NOTES[r['package']]
  attempt=next((x for x in r.get('attempts',[]) if x['description_id']==r.get('matched_description_id')),None)
  if status not in ('unverified',) and not (attempt and attempt.get('swedish')):
   raise ValueError(r['package']+': no matched public Swedish')
  results.append(dict(package=r['package'],popcon_rank=r['popcon_rank'],batch=r['batch'],
   source_sha256=r['source_sha256'],candidate_sha256=r['candidate_sha256'],
   description_id=r.get('matched_description_id'),public_html_sha256=attempt['html_sha256'] if attempt else None,
   observed_at=attempt['observed_at'] if attempt else r['observed_at'],
   observation_file_sha256=hashlib.sha256(raw).hexdigest(),
   method='assistant_separate_public_source_comparison',status=status,note=note,
   compared_at=time.time(),owner_observed=None,approval_observed=None,ddtss_action=False))
 out=ROOT/'DDTP-advisory-200-202-semantic-findings.json'
 out.write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
 print(out.name,len(results),hashlib.sha256(out.read_bytes()).hexdigest())
if __name__=='__main__':main()
