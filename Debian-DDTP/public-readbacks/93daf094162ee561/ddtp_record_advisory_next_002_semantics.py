#!/usr/bin/env python3
"""Record separate source comparisons for the next ranked read-only batch."""
import hashlib,json,time
from pathlib import Path
from ddtp_queue_correct_worker import sha
ROOT=Path(__file__).resolve().parent
NOTES={'libkf5auth-data': ('no_change_needed', 'The public text retains system policy/authentication abstraction, privileged actions, KDE Frameworks 5 and data files.'), 'libkpathsea6': ('no_change_needed', 'The public text retains the TeX Live runtime part of Kpathsea, generic path searching, configuration and TeX-specific file searching.'), 'libspectre1': ('no_change_needed', 'The public text retains PostScript rendering, the easy-to-use handling/rendering API and the shared library.'), 'gir1.2-gnomedesktop-3.0': ('no_change_needed', 'The public text retains GnomeDesktop GTK 3 introspection data, include files and static library as described by the source.'), 'gnome-calculator': ('no_change_needed', 'The public text retains graphical financial, logical and scientific modes and multiple-precision arithmetic for accuracy.'), 'kinfocenter': ('no_change_needed', 'The public text retains the centralized system/desktop overview and independently runnable modules grouped in the information center.'), 'plasma-workspace-data': ('no_change_needed', 'The public text retains Plasma Desktop, Mobile and Bigscreen, shared KCM configuration screens, applets, libraries and data files.'), 'python3-setproctitle': ('no_change_needed', 'The public text retains changing process titles in ps/top, forked child task identification, PostgreSQL and OpenSSH, and Python 3.'), 'libpkcs11-helper1t64': ('no_change_needed', 'The public text retains multiple providers, token certificate enumeration and selection by serialized ID, card events, session expiry, and limitations on managing card contents.'), 'plasma-desktop-data': ('optional_clarification', 'The public text retains the desktop effects, scalable graphics, usability and Plasma shell data. Komponenter is broader than widgets; grafiska komponenter or widgetar would preserve the title’s specificity.'), 'libslirp0': ('no_change_needed', 'The public text retains general TCP/IP emulation, user-mode networking, virtual machines, containers and tools.'), 'python3-numpy-dev': ('optional_clarification', 'The public text retains multidimensional arrays, broadcasting, language integration, numerical operations and headers for Python 3 C/C++ extensions. Arrayobjekt would explicitly preserve object in N-dimensional array object.'), 'libkf5itemviews5': ('no_change_needed', 'The public text retains additional Qt ItemModel widgets, grouping and filtering, and KDE Frameworks 5.'), 'python3-zope.interface': ('no_change_needed', 'The public text retains object interfaces, conformance to APIs/contracts, Design by Contract support and Python 3.'), 'libkf5itemviews-data': ('no_change_needed', 'The public text retains Qt ItemModel widgets, grouping, filtering, KDE Frameworks 5 and translations.')}
def main():
 raw=(ROOT/'DDTP-advisory-next-public-observations-002.jsonl').read_bytes()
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
 out=ROOT/'DDTP-advisory-next-semantic-findings-002.json'
 out.write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
 print(out.name,len(results),hashlib.sha256(out.read_bytes()).hexdigest())
if __name__=='__main__':main()
