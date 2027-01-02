#!/usr/bin/env python3
"""Record separate source comparisons for the next ranked read-only batch."""
import hashlib,json,time
from pathlib import Path
from ddtp_queue_correct_worker import sha
ROOT=Path(__file__).resolve().parent
NOTES={'libio-socket-ip-perl': ('no_change_needed', 'The public text retains protocol-independent IPv4/IPv6 connections and listeners, getaddrinfo, IPv4 fallback and IO::Socket::INET compatibility.'), 'locate': ('no_change_needed', 'The public text retains updatedb indexing files and directories and GNU locate querying the index.'), 'libqt6openglwidgets6': ('no_change_needed', 'The public text retains Qt widgets, QtOpenGL classes, OpenGL 3D rendering and limited GUI support, and the rendering widget.'), 'libxml-sax-base-perl': ('no_change_needed', 'The public text retains SAX base classes, event dispatch, handler/AUTOLOAD checks, forwarding unhandled events and XML::SAX::Exception.'), 'libhtml-parser-perl': ('no_change_needed', 'The public text retains separation from libwww-perl, markup/content recognition, event handlers and incremental parsing of arbitrary chunks.'), 'libbabl-0.1-0': ('no_change_needed', 'The public text retains dynamic any-to-any pixel format conversion, buffer types and creation of new formats.'), 'libdjvulibre21': ('no_change_needed', 'The public text retains DjVu runtime support and library.'), 'liblzf1': ('no_change_needed', 'The public text retains the C LZF implementation, typical compression ratios and memcpy-like decompression speed.'), 'gwenview': ('no_change_needed', 'The public text retains browsing, editing, annotation, file management and standalone/embedded Konqueror viewing.'), 'libopenh264-8': ('no_change_needed', 'The public text retains H.264 encoding and decoding and real-time use such as WebRTC.'), 'golang-github-containers-common': ('no_change_needed', 'The public text retains shared configuration files for other container projects and the repository namespace.'), 'libkgapi-data': ('no_change_needed', 'The public text retains the C++ Google service APIs, former library name and data files.'), 'totem-common': ('no_change_needed', 'The public text retains the GNOME media player, supported formats, common data and translations.'), 'libtotem0': ('no_change_needed', 'The public text retains the main library used by Totem and its plugins and the advice against manual installation.')}
NOTES['libkf5guiaddons-data']=('no_change_needed','The public text retains Qt widgets for colours, fonts and text and shared data files.')

def main():
 raw=(ROOT/'DDTP-advisory-next-public-observations-004.jsonl').read_bytes()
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
 out=ROOT/'DDTP-advisory-next-semantic-findings-004.json'
 out.write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
 print(out.name,len(results),hashlib.sha256(out.read_bytes()).hexdigest())
if __name__=='__main__':main()
