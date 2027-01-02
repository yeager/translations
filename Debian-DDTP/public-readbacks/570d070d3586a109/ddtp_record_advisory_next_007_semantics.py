#!/usr/bin/env python3
"""Record separate source comparisons for the next ranked read-only batch."""
import hashlib,json,time
from pathlib import Path
from ddtp_queue_correct_worker import sha
ROOT=Path(__file__).resolve().parent
NOTES={'libpcp-gui2': ('no_change_needed', 'The public text retains the runtime environment for pmtime time-control services and PCP performance data.'), 'libpcp-trace2': ('no_change_needed', 'The public text retains event/value tracing through pmdatrace and PCP data retrieval.'), 'pcp': ('no_change_needed', 'The public text retains the framework and services for system-level performance monitoring and management.'), 'python3-userpath': ('no_change_needed', 'The public text retains command-line/Python interfaces, user-only PATH modification and no elevated privileges.'), 'libfcitx5core7': ('optional_clarification', 'The public text retains Fcitx5, extensibility, toolkits, D-Bus, desktop environments, Wayland/Xorg and IBus compatibility. Ramverk för inmatningsmetoder more explicitly retains input method than inmatningsramverk.'), 'fcitx5': ('optional_clarification', 'The public text retains Fcitx5, extensibility, toolkits, D-Bus, desktop environments, Wayland/Xorg and IBus compatibility. Ramverk för inmatningsmetoder more explicitly retains input method than inmatningsramverk.'), 'librtlsdr0': ('optional_clarification', 'The public text retains software-defined radio, RTL2832U and DVB-T/DAB USB devices. Programvara för en programvarudefinierad radiomottagare would make the receiver software distinction explicit.'), 'libfcft4t64': ('no_change_needed', 'The public text retains font loading/cache, glyph rasterization, FontConfig/FreeType2/pixman and fallback ordering.'), 'odbcinst': ('no_change_needed', 'The public text retains UnixODBC abstraction, configuration access and installation/management of driver configuration.'), 'python3-nltk': ('no_change_needed', 'The public text retains NLTK, 50+ corpora, WordNet and text processing, tagging, parsing and semantic reasoning.'), 'libpcp-archive1': ('no_change_needed', 'The public text retains the runtime for writing PCP archives and performance data abstraction.'), 'libpackagekitqt6-2': ('correction_recommended', 'The source says file handlers, while filhanterare usually denotes file managers. Program som hanterar filer more clearly preserves the intended software handlers.'), 'clang': ('no_change_needed', 'The public text retains LLVM front ends, GCC replacement, C++ standards and the default compiler dependency package.'), 'libgrantleetheme-plugins': ('no_change_needed', 'The public text retains KDE PIM Grantlee theme support and plugins distributed with the library.'), 'libpcp3': ('no_change_needed', 'The public text retains the transitional package and safe removal after libpcp4 installation.')}
def main():
 raw=(ROOT/'DDTP-advisory-next-public-observations-007.jsonl').read_bytes()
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
 out=ROOT/'DDTP-advisory-next-semantic-findings-007.json'
 out.write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
 print(out.name,len(results),hashlib.sha256(out.read_bytes()).hexdigest())
if __name__=='__main__':main()
