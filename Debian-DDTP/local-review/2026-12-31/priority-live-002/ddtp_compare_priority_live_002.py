#!/usr/bin/env python3
"""Compare captured live text with English; produce advisory corrections only."""
import json
from pathlib import Path
from ddtp_queue_correct_worker import sha
ROOT=Path(__file__).resolve().parent
NOTES={
 'zlib1g':('equivalent','Deflate, gzip, PKZIP and the shared runtime library are preserved.'),
 'gvfs':('equivalent','Separate mount processes, D-Bus, GIO integration and FUSE access are covered.'),
 'xz-utils':('equivalent','The XZ/LZMA relationship, commands, compatibility and five format features are covered.'),
 'libglx-mesa0':('equivalent','The OpenGL compatibility disclaimer, authorization and GLX/DRI module distinction are preserved.'),
 'libuv1t64':('needs_correction','The English word timers remains in the Swedish paragraph.'),
 'ipp-usb':('needs_correction','Use the established användarrymden term consistently for userland.'),
 'libsbc1':('needs_correction','The short description repeats codec and uses an awkward runtime-library phrase.'),
 'switcheroo-control':('needs_correction','The default forcibly selects the integrated GPU; make the force explicit.'),
}
def main():
 rows=json.loads((ROOT/'DDTP-priority-live-snapshots-002.json').read_text())
 reviews=[]; proposals=[]
 for r in rows:
  assert sha(r['original_short'],r['original_long'])==r['source_sha256']
  assert sha(r['candidate_short'],r['candidate_long'])==r['candidate_sha256']
  status,note=NOTES[r['package']]
  short,long=r['candidate_short'],r['candidate_long']
  if r['package']=='libuv1t64':long=long.replace('timers eller','tidtagare eller')
  if r['package']=='ipp-usb':long=long.replace('användarutrymmet','användarrymden')
  if r['package']=='libsbc1':short='SBC-kodek – körningsbibliotek'
  if r['package']=='switcheroo-control':
   long=long.replace('gör detta paket som\n standard att den integrerade GPU:n används','tvingar detta paket som\n standard den integrerade GPU:n att användas')
  review=dict(r,comparison=status,note=note,advisory_only=True)
  reviews.append(review)
  if status=='needs_correction':
   assert (short,long)!=(r['candidate_short'],r['candidate_long'])
   proposals.append(dict(r,candidate_short=short,candidate_long=long,
     previous_sha256=r['candidate_sha256'],candidate_sha256=sha(short,long),
     advisory_only=True,language_checked=True,review_note=note))
 for name,data in [('comparisons',reviews),('proposals',proposals)]:
  (ROOT/f'DDTP-priority-live-{name}-002.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
 print('Compared',len(reviews),'proposals',len(proposals))
if __name__=='__main__':main()
