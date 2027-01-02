#!/usr/bin/env python3
"""Correct nine exact legacy 005 QA holds; leave two literal false positives held."""
import json
from pathlib import Path
from ddtp_build_debian_fallback import INDEX
from ddtp_bind_model_pending_review import digest
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_structure_gate import structure_issues
from ddtp_correct_fallback_lists_001 import para
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'DDTP-legacy-independent-005.json'
NAMES=['libindi-data','libtbb-dev','libibumad3','bsdmainutils','python3-rsa','python3-django-stronghold','libcmark-gfm-extensions0.29.0.gfm.13','libcmark-gfm0.29.0.gfm.13','lighttpd-mod-openssl']
NOTES={
'libindi-data':'Capitalized INDI synopsis; XML/DCS control functions and shared data scope retained.',
'libtbb-dev':'Source parenthetical Note colon restored as Swedish Observera:; i386/Pentium4 constraint retained.',
'libibumad3':'Capitalized InfiniBand synopsis; uMAD kernel-layer functions and shared library retained.',
'bsdmainutils':'Capitalized transitional package synopsis; safe removal claim retained.',
'python3-rsa':'Synopsis avoids repetitive Python while retaining pure-Python implementation for Python 3; RSA/PKCS#1 detail unchanged.',
'python3-django-stronghold':'Terminal punctuation aligned with source; login-required default and Python 3 package scope unchanged.',
'libcmark-gfm-extensions0.29.0.gfm.13':'Terminal punctuation aligned with source; CommonMark GitHub flavor and extension library retained.',
'libcmark-gfm0.29.0.gfm.13':'Terminal punctuation aligned with source; CommonMark GitHub flavor and gfm library retained.',
'lighttpd-mod-openssl':'HTTPS scheme is now a separate exact token after prefixet; OpenSSL/lighttpd TLS role unchanged.',
}
def build():
 source={r['package']:r for r in json.loads(SOURCE.read_text())}
 release=digest(INDEX/'InRelease')
 out=[]
 for name in NAMES:
  old=source[name]
  short=old['candidate_short'];long=old['candidate_long']
  if name=='libindi-data':short='Biblioteket Instrument-Neutral Device Interface – gemensamma data'
  elif name=='libtbb-dev':
   long=long.replace('(Observera att paketet, om du använder i386-arkitekturen med 32-bitars Intel\n eller kompatibel maskinvara, endast stöder Pentium4-kompatibla och senare\n processorer.)',
                    '(Observera: om du använder i386-arkitekturen med 32-bitars Intel eller kompatibel maskinvara stöder paketet endast Pentium4-kompatibla och senare processorer.)')
  elif name=='libibumad3':short='Bibliotek för InfiniBand Management Datagram i användarrymden (uMAD)'
  elif name=='bsdmainutils':short='Övergångspaket för fler verktyg från FreeBSD'
  elif name=='python3-rsa':short='RSA-implementation i ren Python 3'
  elif name=='python3-django-stronghold':long=long.rstrip('.')
  elif name in ('libcmark-gfm-extensions0.29.0.gfm.13','libcmark-gfm0.29.0.gfm.13'):long=long.rstrip('.')
  elif name=='lighttpd-mod-openssl':long=long.replace('Med denna modul går det\n att betjäna https://-adresser.',
                                              'Med modulen kan lighttpd hantera webbadresser med prefixet https://.')
  if name in ('libtbb-dev','lighttpd-mod-openssl'):
   long='\n .\n'.join(para(p.replace('\n ',' ')) for p in long.split('\n .\n'))
  issues=structure_issues(old['original_long'],long)
  if issues:raise ValueError((name,issues))
  out.append(dict(old,candidate_short=short,candidate_long=long,local_short=short,
                  structured_candidate_long=long,structured_source_sha256=old['source_sha256'],
                  structured_candidate_sha256=sha(short,long),language_checked=True,
                  second_pass_checked=False,advisory_only=True,signed_release_sha256=release,
                  previous_candidate_sha256=candidate_sha(old),
                  provenance='manual exact-source correction of legacy 005 QA hold'))
 return out
if __name__=='__main__':
 out=ROOT/'DDTP-legacy-005-corrected-001-v2.json'
 rows=build();out.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 print(out,len(rows))
