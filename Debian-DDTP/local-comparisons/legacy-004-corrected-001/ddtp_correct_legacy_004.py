#!/usr/bin/env python3
"""Correct ten exact legacy 004 semantic/style holds; preserve LSP name hold."""
import json
from pathlib import Path
from ddtp_build_debian_fallback import INDEX
from ddtp_bind_model_pending_review import digest
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_structure_gate import structure_issues
from ddtp_correct_fallback_lists_001 import para
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'DDTP-legacy-independent-004.json'
NAMES=['gir1.2-xdp-1.0','aria2','clamdscan','apt-listbugs','libharfbuzz-dev','libqt6statemachine6','liblerc-dev','libcolord-gtk4-1t64','android-libcutils','libucx0']
NOTES={
'gir1.2-xdp-1.0':'Capitalized synopsis to match Flatpak source; GIO, D-Bus, runtimes and GIRepository scope unchanged.',
'aria2':'Capitalized high-speed download synopsis; resumed segmented downloads and protocol list retained.',
'clamdscan':'Antivirus utility (not generic virus tool) restored in synopsis; daemon CLI and related package roles retained.',
'apt-listbugs':'The phrase uppgradering med APT now clearly describes upgrades performed using APT; Debian BTS and critical-bug safety context retained.',
'libharfbuzz-dev':'OpenType shaping translated as textformning; Layout, script-specific logic and development files retained.',
'libqt6statemachine6':'SCXML-filen compound repaired; dynamic/generated state machines and data models retained.',
'liblerc-dev':'Capitalized LERC synopsis; RGB/Byte, pixel error bounds and development scope retained.',
'libcolord-gtk4-1t64':'Input and output devices now explicitly in- och utmatningsenheter; colord and calibration retained.',
'android-libcutils':'Capitalized Android C synopsis; SDK-only use and common library functionality retained.',
'libucx0':'Capitalized UCX synopsis; MPI, PGAS/OpenSHMEM, RPC and inter-/intra-node communication retained.',
}
def build():
 source={r['package']:r for r in json.loads(SOURCE.read_text())}
 release=digest(INDEX/'InRelease')
 out=[]
 for name in NAMES:
  old=source[name]
  short=old['candidate_short'];long=old['candidate_long']
  if name=='gir1.2-xdp-1.0':short='Bibliotek för Flatpak-portaler – introspektionsdata'
  elif name=='aria2':short='Snabbt hämtningsverktyg för kommandoraden'
  elif name=='clamdscan':short='Antivirusverktyg för Unix – skannerklient'
  elif name=='apt-listbugs':long=long.replace('uppgradering av APT','uppgradering med APT')
  elif name=='libharfbuzz-dev':
   short='Utvecklingsfiler för OpenTypes textformningsmotor'
   long=long.replace('formateringsmotorn','textformningsmotorn')
  elif name=='libqt6statemachine6':long=long.replace('SCXML- filen','SCXML-filen')
  elif name=='liblerc-dev':short='Bibliotek för rasterkomprimering med begränsat fel (utvecklingsfiler)'
  elif name=='libcolord-gtk4-1t64':
   short=short.replace('GTK 4','GTK4')
   long=long.replace('in- och utenheter','in- och utmatningsenheter').replace('GTK 4','GTK4')
  elif name=='android-libcutils':short='Bibliotek med Android-verktygsfunktioner för C'
  elif name=='libucx0':short='Bibliotek för Unified Communication X'
  if name in ('apt-listbugs','libharfbuzz-dev','libqt6statemachine6','libcolord-gtk4-1t64'):
   long='\n .\n'.join(para(p.replace('\n ',' ')) for p in long.split('\n .\n'))
  issues=structure_issues(old['original_long'],long)
  if issues:raise ValueError((name,issues))
  out.append(dict(old,candidate_short=short,candidate_long=long,local_short=short,
                  structured_candidate_long=long,structured_source_sha256=old['source_sha256'],
                  structured_candidate_sha256=sha(short,long),language_checked=True,
                  second_pass_checked=False,advisory_only=True,signed_release_sha256=release,
                  previous_candidate_sha256=candidate_sha(old),
                  provenance='manual exact-source correction of legacy 004 held revision'))
 return out
if __name__=='__main__':
 out=ROOT/'DDTP-legacy-004-corrected-001-v3.json'
 rows=build();out.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 print(out,len(rows))
