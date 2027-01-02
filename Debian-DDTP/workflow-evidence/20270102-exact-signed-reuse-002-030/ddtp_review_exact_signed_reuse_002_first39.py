#!/usr/bin/env python3
"""Bind a separate source comparison of the first 39 reuse rows to signed evidence."""
import hashlib,json,time
from pathlib import Path
from ddtp_build_debian_fallback import ROOT,INDEX,verify_indexes,descriptions
from ddtp_current_description_index import package_index
from ddtp_exact_signed_reuse import english_index,translation_memory,align_final_stop
from ddtp_local_workbench import collapse,parts
from ddtp_queue_correct_worker import sha,candidate_sha

NOTES={
'xpenguins':'Window penguins and humorous network-screen example retained.',
'libkf6itemviews-dev':'Qt ItemModels, grouping, filtering, KDE 6 and development files retained.',
'elpa-vterm':'Emacs/libvterm, compiled implementation, performance and elisp files retained.',
'tmispell-voikko':'Wrapper is rendered omslag in the short and long. Use an interface that wraps Ispell, for example Ispell-kompatibelt gränssnitt för Voikko, while retaining the command fallback.',
'ansiweather':'Shell script, ANSI/Unicode and OpenWeatherMap retained.',
'tuxpaint-config':'Configuration files/options and administrator click interface retained.',
'bin86':'The phrase as86 och ld86 distributionen is grammatically awkward; distributionen med as86 och ld86 would read more clearly.',
'wcanadian':'Canadian word list, exact file, look and size variants retained.',
'cec-utils':'Pulse-Eight adapter, other CEC hardware and utilities retained.',
'fonts-vazirmatn':'Persian-Arabic family, nine weights and 2015 origin retained; nio olika teckenvikter would clarify typographic weights.',
'gnome-recipes':'Recipe suggestions, collection, personal storage and sharing retained.',
'gnome-recipes-data':'Recipe collection and architecture-independent data retained.',
'fp-units-gtk2':'Pascal dialects, RTL/FCL, GTK 2 units and dependency retained.',
'gir1.2-gucharmap-2.90':'Unicode browser widget, program reference and introspection data retained.',
'hmmer':'The first paragraph repeats sekvensinriktningar. Use multipla sekvensaligneringar as the query and profile-based hidden Markov models in the short.',
'erlang-yaws':'Erlang HTTP 1.1 server, lightweight per-client processes and embedded mode retained.',
'kbibtex':'Bibliography editing, online sources, PubMed, local files and export formats retained.',
'libclapper-0.0-0':'GStreamer/GTK4, playback queue, drag/drop and hardware acceleration retained.',
'libclapper-gtk-0.0-0':'GTK integration, playback queue and named acceleration APIs retained.',
'tuxtype':'Typing practice, fish/key interaction and difficulty levels retained.',
'faac':'Transition from faac to faac-frontend and safe removal retained.',
'mlterm':'Encoding identifiers and locale selection retained. Same as remains English and anti-alias could use kantutjämning; review terminology.',
'statserial':'Serial signal table, pin counts and handshaking status retained.',
'libhivex-bin':'Registry hive read/write and command-line utilities retained.',
'r-cran-sem':'Final clause duplicates modeller and two-stage least squares is incomplete. Use minsta kvadratmetoden i två steg.',
'gambas3-gb-logging':'Basic interpreter, object extensions, non-clone caveat and logging retained.',
'libitm1-i386-cross':'Transaction support and synchronization of shared-memory accesses retained.',
'libquadmath0-i386-cross':'Quad precision, __float128 and Fortran REAL(16) retained.',
'libubsan1-i386-cross':'Sanitizer flag, runtime instrumentation and C/C++ retained.',
'libforms2t64':'XForms shared library, widgets, callbacks and extensibility retained.',
'muttprint':'Formatting, optional graphics, headers and landscape two-up output retained.',
'7kaa':'Free in the GPL context means fri, not gratis. Replace Ett gratis Seven Kingdoms with Ett fritt Seven Kingdoms.',
'archivemount':'FUSE mounting, writable archives, unmount updates and formatraw retained. Check the FUSE- filsystem spacing.',
'bidiv':'Logical-to-visual Hebrew conversion and other BiDi languages retained.',
'rsakeyfind':'Held for security scope review; no semantic approval.',
'airgraph-ng':'Held for security scope review; no semantic approval.',
'libcatalyst-view-tt-perl':'Template selection, all Catalyst variable identifiers and output destination retained.',
'redland-utils':'RDF processing, query languages and output formats retained. Prefer serialisera RDF i formaten RDF/XML, N-Triples, Turtle och RSS 1.0.',
'ruby-googleauth':'Google API authorization and Application Default Credentials retained.',
}
FLAGS={'tmispell-voikko','hmmer','r-cran-sem','7kaa'}
OPTIONAL={'bin86','fonts-vazirmatn','mlterm','archivemount','redland-utils'}
HELD={'rsakeyfind','airgraph-ng'}
def digest(raw):return hashlib.sha256(raw).hexdigest()
def main():
 verify_indexes()
 path=ROOT/'DDTP-exact-signed-reuse-002.json';raw=path.read_bytes()
 rows=json.loads(raw)[:39]
 assert len(rows)==39 and {r['package'] for r in rows}==set(NOTES)
 english=english_index(r for f in ('Translation-en.xz','Translation-contrib-en.xz') for r in descriptions(INDEX/f))
 shorts,paras,_=translation_memory(english,descriptions(INDEX/'Translation-sv.bz2'))
 current=package_index();findings=[]
 for r in rows:
  name=r['package'];md=r['description_md5']
  assert md in current.get(name,set()) and english[md]==(r['original_short'],r['original_long'])
  assert sha(r['original_short'],r['original_long'])==r['source_sha256'] and candidate_sha(r)==r['candidate_sha256']
  refs=r['reuse_sources']
  assert all((r['candidate_short'],ref) in shorts[r['original_short']] for ref in refs['short'])
  en,sv=parts(r['original_long']),parts(r['candidate_long'])
  assert len(en)==len(sv)==len(refs['paragraphs'])
  for a,b,ids in zip(en,sv,refs['paragraphs'],strict=True):
   assert ids and all(any(ref==mdref and collapse(align_final_stop(a,target))==b
       for target,mdref in paras[a]) for ref in ids),(name,a,ids)
  status=('scope_hold' if name in HELD else 'correction_recommended' if name in FLAGS else
          'optional_clarification' if name in OPTIONAL else 'no_material_issue_identified')
  findings.append({k:r[k] for k in ('package','description_md5','source_sha256','candidate_sha256','reuse_sources')}
                  |dict(status=status,note=NOTES[name],signed_provenance_verified=True))
 out=dict(batch=path.name,batch_sha256=digest(raw),release_sha256=digest((INDEX/'InRelease').read_bytes()),
          reviewed_at=time.time(),advisory_only=True,rows=findings)
 dest=ROOT/'DDTP-exact-signed-reuse-002-first39-findings.json'
 with dest.open('x') as f:json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
 print(len(findings),{s:sum(r['status']==s for r in findings) for s in sorted({r['status'] for r in findings})},digest(dest.read_bytes()))
if __name__=='__main__':main()
