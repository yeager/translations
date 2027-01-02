#!/usr/bin/env python3
"""Record separate source comparisons for the next ranked read-only batch."""
import hashlib,json,time
from pathlib import Path
from ddtp_queue_correct_worker import sha
ROOT=Path(__file__).resolve().parent
NOTES={'libvirt-daemon-driver-storage': ('no_change_needed', 'The public text retains the stable hypervisor API, optional drivers and access to local disk images.'), 'libgsound0t64': ('no_change_needed', 'The public text retains system sounds, GObject Introspection, libcanberra wrapping and shared library.'), 'cmake': ('no_change_needed', 'The public text retains platform/compiler-independent configuration, native makefiles/workspaces and complex build generation.'), 'gir1.2-webkit2-4.1': ('no_change_needed', 'The public text retains WebKit origins, embedding, supported web technologies, GTK 3 API 4.1 and introspection bindings.'), 'gir1.2-javascriptcoregtk-4.1': ('no_change_needed', 'The public text retains lexer/parser, LLInt and JIT tiers, GTK API 4.1 and introspection data.'), 'diodon': ('no_change_needed', 'The public text retains Vala, Linux clipboard management, Ubuntu indicator, selection/clipboard synchronization and Zeitgeist history.'), 'remmina-plugin-secret': ('no_change_needed', 'The public text retains Remmina protocols and the plugin storing and retrieving passwords through GNOME Keyring or KWallet.'), 'libfcgi0t64': ('no_change_needed', 'The public text retains FastCGI’s scalable language-independent CGI extension, performance and shared libraries.'), 'libkirigamitemplates6': ('no_change_needed', 'The public text retains QtQuick mobile and desktop components, Kirigami guidelines, platforms, dependencies and template library.'), 'lxsession-data': ('no_change_needed', 'The public text retains LXSession as LXDE default session manager and common files.'), 'libgmp-dev': ('correction_recommended', 'Header files are rendered as huvudfiler, which does not identify C/C++ header files. Use headerfiler. Multiprecision arithmetic is rendered as flerpunktsaritmetik; aritmetik med multipel precision is more precise. The C/C++ bindings and MPFR relocation are retained.'), 'layer-shell-qt': ('no_change_needed', 'The public text retains the Wayland wl-layer-shell protocol, Qt component and plugin.'), 'php-gd': ('no_change_needed', 'The public text retains the default GD module, PHP description and dependency on PHP 8.6.'), 'libpython3.14': ('no_change_needed', 'The public text retains Python 3.14, class library, network/administration/sound/graphics uses and the shared runtime versus statically linked interpreter.'), 'libpcp-web1': ('no_change_needed', 'The public text retains PMDA JSON metric extraction and Performance Co-Pilot data abstraction and processing.')}
def main():
 raw=(ROOT/'DDTP-advisory-next-public-observations-006.jsonl').read_bytes()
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
 out=ROOT/'DDTP-advisory-next-semantic-findings-006.json'
 out.write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
 print(out.name,len(results),hashlib.sha256(out.read_bytes()).hexdigest())
if __name__=='__main__':main()
