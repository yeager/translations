#!/usr/bin/env python3
"""Record separate source comparisons for the next ranked read-only batch."""
import hashlib,json,time
from pathlib import Path
from ddtp_queue_correct_worker import sha
ROOT=Path(__file__).resolve().parent
NOTES={'libxml-namespacesupport-perl': ('no_change_needed', 'The public text retains namespace-based XML processing, the prefix-to-URI map and basic checks.'), 'gstreamer1.0-gtk3': ('no_change_needed', 'The public text retains filter graphs, real-time audio/video processing, extensible types and processing capabilities, and the GTK+3 plugin.'), 'libsepol2': ('no_change_needed', 'The public text retains mandatory access control, the Flask architecture, policy models and the API used by checkpolicy and load_policy for binary policy transformations.'), 'libdee-1.0-4': ('no_change_needed', 'The public text retains synchronization in the title, D-Bus communication objects and shared libraries for applications.'), 'libfile-sharedir-perl': ('no_change_needed', 'The public text retains runtime non-code file discovery, companion modules and accessibility to the wider Perl community.'), 'wireguard-tools': ('no_change_needed', 'The public text retains the kernel VPN, Noise, design comparisons, UDP and the wg configuration tool.'), 'libkf5kiontlm5': ('no_change_needed', 'The public text retains local and remote file access, protocol support and NTLM authentication.'), 'libakonadisearch-plugins': ('no_change_needed', 'The public text retains Akonadi PIM server searching and runtime plugins.'), 'python3-cycler': ('no_change_needed', 'The public text retains cycling over matplotlib artist styles, arbitrary keyword arguments, composable Cycler and Python 3.'), 'python3-kiwisolver': ('no_change_needed', 'The public text retains the Cassowary algorithm, independent C++ implementation, performance and memory figures, Python bindings and Python 3.'), 'libkimageannotator-common': ('optional_clarification', 'The public text retains the kImageAnnotator library, ksnip and architecture-independent translation files. Kommentera bilder can narrow annotate images to comments; annotera bilder better includes graphical marks.'), 'crun': ('no_change_needed', 'The public text retains OCI Linux containers, the C implementation as an alternative to runc, speed and memory focus, and use through container engines.'), 'kate-data': ('no_change_needed', 'The public text retains shared architecture-independent data files for the Kate editor.'), 'python3-pil.imagetk': ('no_change_needed', 'The public text retains ImageTk, Python 3 and the Tk dependency of python-pil.'), 'python3-webencodings': ('no_change_needed', 'The public text retains WHATWG encoding aliases, overriding rules, BOM precedence, Python encoders/decoders and the Python 3 module.')}
def main():
 raw=(ROOT/'DDTP-advisory-next-public-observations-005.jsonl').read_bytes()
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
 out=ROOT/'DDTP-advisory-next-semantic-findings-005.json'
 out.write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
 print(out.name,len(results),hashlib.sha256(out.read_bytes()).hexdigest())
if __name__=='__main__':main()
