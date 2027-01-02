#!/usr/bin/env python3
"""Record separate source comparisons for the next ranked read-only batch."""
import hashlib,json,time
from pathlib import Path
from ddtp_queue_correct_worker import sha
ROOT=Path(__file__).resolve().parent
NOTES={'libfcitx5gclient2': ('optional_clarification', 'The public text retains the input framework and D-Bus client; GTK+ and Qt toolkits are rendered as verktygslådorna, where verktygsuppsättningarna would be more precise.'), 'libsignon-qt5-1': ('no_change_needed', 'The public text retains Accounts/SSO, Linux/POSIX and Qt5 shared libraries.'), 'python3-dbus.mainloop.pyqt5': ('no_change_needed', 'The public text retains dbus-python Qt main-loop support, GLib default on UNIX and Python 3.'), 'alsa-topology-conf': ('no_change_needed', 'The public text retains ALSA topology configuration for specific hardware and the ALSA expansion.'), 'python3-mergedeep': ('correction_recommended', 'The source explicitly allows a deep merge into an existing dictionary as an alternative to leaving source dictionaries unchanged. The public text only describes merging without modifying source objects.'), 'python3-pyyaml-env-tag': ('no_change_needed', 'The public text retains YAML environment-variable references, Python port of the Ruby library and Python 3.'), 'python3-jedi': ('no_change_needed', 'The public text retains Python autocompletion with/without syntax errors, dynamic-language limitations and builtins support.'), 'python3-tdb': ('no_change_needed', 'The public text retains TDB’s GDBM-style API, multiple writers, locking, transactions and Python 3 bindings.'), 'python3-lunr': ('no_change_needed', 'The public text retains Lunr full-text search, inverted indexing, tradeoffs, startup index loading and Python 3.'), 'bison': ('correction_recommended', 'Parser generator and parsers are rendered as tolkgenerator and tolkar, which suggest interpreters. Generator för syntaxanalysatorer and syntaxanalysatorer preserve the compiler terminology.'), 'libxrender-dev': ('correction_recommended', 'The source explicitly names C header files. C-huvudfiler is misleading; use C-headerfiler. The rendering model, static library and links are retained.'), 'libzxing4': ('correction_recommended', 'The source distinguishes runtime and detection performance improvements. Körtid och funktioner loses detection performance; specify detekteringsprestanda. Barcode formats and read/write support are retained.'), 'libfolks-eds26': ('no_change_needed', 'The public text retains multi-source person aggregation into metacontacts and the EDS backend.'), 'libheif-plugin-dav1d': ('no_change_needed', 'The public text retains HEIF/AVIF standards, HEVC/AV1, codec plugins and dav1d AV1 decoding.'), 'firefox-esr-l10n-pt-br': ('no_change_needed', 'The public text retains Firefox ESR and Brazilian Portuguese localization.')}
def main():
 raw=(ROOT/'DDTP-advisory-next-public-observations-009.jsonl').read_bytes()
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
 out=ROOT/'DDTP-advisory-next-semantic-findings-009.json'
 out.write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
 print(out.name,len(results),hashlib.sha256(out.read_bytes()).hexdigest())
if __name__=='__main__':main()
