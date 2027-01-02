#!/usr/bin/env python3
"""Record separate source comparisons for the next ranked read-only batch."""
import hashlib,json,time
from pathlib import Path
from ddtp_queue_correct_worker import sha
ROOT=Path(__file__).resolve().parent
NOTES={'libkf5iconthemes-data': ('no_change_needed', 'The public text retains icon theme access in Qt, reuse of classes by iconloader and others, and data files.'), 'libtypes-serialiser-perl': ('no_change_needed', 'The public text retains extra datatypes, JSON/CBOR, shared constants and containers, and interoperability.'), 'libvirt-daemon-driver-qemu': ('no_change_needed', 'The public text retains the stable hypervisor API, optional drivers, programming languages, and QEMU connection driver.'), 'snmpd': ('no_change_needed', 'The public text retains the SNMP framework, agents and clients, and the daemon listening and responding to requests.'), 'iw': ('no_change_needed', 'The public text retains configuration and information display, nl80211, recent hardware, iwconfig deprecation and the migration recommendation.'), 'thunar-media-tags-plugin': ('no_change_needed', 'The public text retains editing tags in Thunar and tag-based renaming in Thunar Bulk Renamer.'), 'libkf5completion-data': ('optional_clarification', 'The public text retains advanced completion and the lower-level class. Komponenter is broader than widgets; widgetar would preserve the Qt-specific term.'), 'thunderbird': ('no_change_needed', 'The public text retains mail/news, RSS/chat, protocols, learning spam filter, tagging, virtual folders, extensions, calendars and XUL.'), 'liboauth0': ('optional_clarification', 'The public text retains OAuth authorization, encoding, request signing and signature verification. Escape-koda would more precisely identify escaping than specialkoda.'), 'libzmq5': ('no_change_needed', 'The public text retains socket extensions, asynchronous queues, messaging patterns, subscriptions, multiple transports and the shared library.'), 'libchromaprint1': ('no_change_needed', 'The public text retains audio fingerprint calculation, Acoustid, accurate identification of recorded tracks and shared library.'), 'libcairomm-1.0-1v5': ('correction_recommended', 'C++ bindings and antialiased vector rendering are retained. The source says multiple target backends; målsystem can imply operating systems or targets. Flera olika bakändar more precisely preserves the Cairo backend distinction.'), 'redis-tools': ('no_change_needed', 'The public text retains the persistent key-value database, atomic changes and queries, lists and sets, command-line client and tools.'), 'libtumbler-1-0t64': ('no_change_needed', 'The public text retains thumbnail requests by URI scheme/MIME type, D-Bus specification and URL, and the shared library.')}
NOTES['installation-report']=('optional_clarification','The public text retains installation reporting, instructions and programs, sending the report to Debian and removal of logs on purge. Felspårningssystem more precisely names the bug tracking system.')

def main():
 raw=(ROOT/'DDTP-advisory-next-public-observations-003.jsonl').read_bytes()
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
 out=ROOT/'DDTP-advisory-next-semantic-findings-003.json'
 out.write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
 print(out.name,len(results),hashlib.sha256(out.read_bytes()).hexdigest())
if __name__=='__main__':main()
