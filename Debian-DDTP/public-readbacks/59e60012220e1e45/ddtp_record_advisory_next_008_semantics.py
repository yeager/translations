#!/usr/bin/env python3
"""Record separate source comparisons for the next ranked read-only batch."""
import hashlib,json,time
from pathlib import Path
from ddtp_queue_correct_worker import sha
ROOT=Path(__file__).resolve().parent
NOTES={'kwayland5-data': ('no_change_needed', 'The public text retains Qt-style server wrappers for Wayland and the Qt5 build.'), 'libphonon4qt5-data': ('no_change_needed', 'The public text retains Phonon’s multimedia abstraction, transitional package and safe removal.'), 'libopendkim11': ('no_change_needed', 'The public text retains OpenDKIM, C library and milter, DKIM signing and verification, RFC 4871 and policy/ADSP.'), 'libimath-3-2-30': ('no_change_needed', 'The public text retains 2D/3D vectors, matrices, mathematical types, half precision, Python bindings and runtime libraries.'), 'folks-common': ('no_change_needed', 'The public text retains aggregating people into metacontacts from multiple sources and shared translations.'), 'ifenslave': ('no_change_needed', 'The public text retains attaching/detaching interfaces, bonding, round-robin load balancing, trunking and kernel support.'), 'php-symfony-deprecation-contracts': ('no_change_needed', 'The public text retains deprecation notices, Symfony Contracts semantics and the PHP framework.'), 'libapache2-mod-perl2': ('no_change_needed', 'The public text retains Perl/Apache integration, configuration sections, Apache::Registry caching and speed figures.'), 'libaccounts-qt5-1': ('no_change_needed', 'The public text retains Accounts and SSO, Linux/POSIX and shared Qt5 libraries.'), 'wireshark-common': ('no_change_needed', 'The public text retains network packet capture and analysis and files shared by wireshark and tshark.'), 'libserialport0': ('no_change_needed', 'The public text retains cross-platform serial-port handling and OS-specific details in the shared library.'), 'mkdocs': ('no_change_needed', 'The public text retains static site generation for project documentation, Markdown and single YAML configuration.'), 'php': ('correction_recommended', 'General-purpose is omitted: allmänt använt translates widely used, not general-purpose. Add för allmän användning. Other PHP and default-package details are retained.'), 'libmpdclient2t64': ('no_change_needed', 'The public text retains low-level asynchronous and high-level synchronous MPD APIs, command implementation and response parsing.'), 'php-mysql': ('correction_recommended', 'General-purpose is omitted: allmänt använt translates widely used, not general-purpose. Add för allmän användning. MySQL and default-package details are retained.')}
def main():
 raw=(ROOT/'DDTP-advisory-next-public-observations-008.jsonl').read_bytes()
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
 out=ROOT/'DDTP-advisory-next-semantic-findings-008.json'
 out.write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
 print(out.name,len(results),hashlib.sha256(out.read_bytes()).hexdigest())
if __name__=='__main__':main()
