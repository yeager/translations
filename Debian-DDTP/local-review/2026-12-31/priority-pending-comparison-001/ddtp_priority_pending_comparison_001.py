#!/usr/bin/env python3
"""Read-only comparison of saved DDTP snapshots; no account attestations or votes."""
import json
from pathlib import Path
from ddtp_postsave_malin_compare import candidates
from ddtp_queue_correct_worker import candidate_sha,sha

NOTES={
 'libbz2-1.0':('equivalent','The library, patent statement, Burrows–Wheeler/Huffman, comparative compression and incompatible .bz2/.bz formats are preserved.'),
 'sysvinit-utils':('equivalent','All three utility names and the scripts formerly in lsb-base are present.'),
 'libusb-0.1-4':('needs_correction','The long text says programming USB programs, which is awkward and obscures development of USB applications.'),
 'libgtk-3-common':('equivalent','The cross-platform toolkit, range of project sizes and common files needed by libraries are preserved.'),
 'libegl1':('equivalent','Vendor-neutral dispatch of OpenGL calls per screen and EGL support are preserved.'),
 'libxcb-xfixes0':('needs_correction','The final advantage concerns creating new extensions, while the translation says managing them.'),
 'cups-daemon':('equivalent','CUPS replaces lpd, supports IPP and has a filtering driver model; the package provides the scheduler/daemon.'),
 'libxcb-randr0':('needs_correction','The final advantage concerns creating new extensions, while the translation says managing them.'),
}

def main():
 selected={r['package']:r for r in candidates() if r['package'] in NOTES}
 out=[]
 for name,(status,note) in NOTES.items():
  if name not in selected:continue
  r=selected[name]
  assert sha(r['original_short'],r['original_long'])==r['source_sha256']
  proposal={}
  if name=='libusb-0.1-4':
   proposal['candidate_long']=r['candidate_long'].replace(
     'Bibliotek för att programmera USB-program utan kunskap om Linuxkärnans interna\n funktioner.',
     'Bibliotek för att utveckla USB-program utan kunskap om Linuxkärnans interna\n funktioner.')
  if name.startswith('libxcb-'):
   proposal['candidate_long']=r['candidate_long'].replace(
     'Enkel hantering av nya tillägg:', 'Enkelt att skapa nya tillägg:')
  if proposal and proposal['candidate_long']==r['candidate_long']:
   raise ValueError(name+': correction did not match')
  out.append({**{k:r[k] for k in ('package','popcon_rank','source_sha256',
      'original_short','original_long','candidate_short','candidate_long')},
      'description_id':r.get('_description_id',r.get('description_id')),'candidate_sha256':candidate_sha(r),'comparison':status,'note':note,
      'proposed_change':proposal,'advisory_only':True,'provenance':'assistant local comparison of saved snapshot; no DDTSS vote'})
 Path('DDTP-priority-pending-comparison-001.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
 print('Compared',len(out),'saved snapshots')
if __name__=='__main__':main()
