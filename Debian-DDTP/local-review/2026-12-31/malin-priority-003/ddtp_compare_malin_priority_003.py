#!/usr/bin/env python3
"""Compare exact read-only Malin-session snapshots and prepare a wording correction."""
import json
from pathlib import Path
from ddtp_queue_correct_worker import sha
ROOT=Path(__file__).resolve().parent
NOTES={
 'zlib1g':'Deflate and the shared runtime library are preserved.',
 'gvfs':'Separate mounts, D-Bus, GIO and FUSE integration are represented.',
 'libglx-mesa0':'The compatibility disclaimer, authorization and GLX/DRI distinction are preserved.',
 'libvdpau1':'The API, hardware offload and wrapper/trace libraries are represented.',
 'libtwolame0':'The short text and several compounds are ungrammatical; the replacement preserves the MPEG layers, patent reason and shared library.',
 'libfwupd3':'Session software, update interfaces and the daemon library are preserved.',
 'libnma-common':'GTK dialogs, UI utilities, translations and GSettings schemas are preserved.',
 'power-profiles-daemon':'All three profiles, hardware limitations and optional device actions are represented.',
}
def main():
 rows=json.loads((ROOT/'DDTP-malin-priority-read-003.json').read_text())
 for r in rows:
  assert sha(r['original_short'],r['original_long'])==r['source_sha256']
  assert sha(r['candidate_short'],r['candidate_long'])==r['candidate_sha256']
  r['comparison_note']=NOTES[r['package']]
  r['comparison']='needs_correction' if r['package']=='libtwolame0' else 'equivalent'
 (ROOT/'DDTP-malin-priority-comparisons-003.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 old=next(r for r in rows if r['package']=='libtwolame0')
 short='MPEG Audio Layer 2-kodningsbibliotek'
 long=(' TwoLAME är en optimerad kodare för MPEG Audio Layer 2. Den bygger på\n'
       ' tooLAME av Mike Cheng, som i sin tur bygger på ISO:s dist10-kod och delar av\n'
       ' LAME.\n .\n'
       ' TwoLAME stöder INTE kodning med MPEG Audio Layer 3 (MP3) på grund av\n'
       ' patentfrågor kring MP3.\n .\n'
       ' Eftersom de flesta MPEG Audio-spelare kan spela filer i lager 2 (MP2)\n'
       ' fungerar TwoLAME dock mycket bra som direkt ersättning för LAME och andra\n'
       ' kodare för lager 3.\n .\n'
       ' Paketet innehåller det delade biblioteket.')
 proposal=dict(old,candidate_short=short,candidate_long=long,
   previous_sha256=old['candidate_sha256'],candidate_sha256=sha(short,long),
   language_checked=True,review_note=NOTES['libtwolame0'])
 (ROOT/'DDTP-malin-priority-proposals-003.json').write_text(json.dumps([proposal],ensure_ascii=False,indent=2)+'\n')
 print('Compared',len(rows),'proposal 1')
if __name__=='__main__':main()
