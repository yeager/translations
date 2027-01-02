#!/usr/bin/env python3
"""Correct four independently identified legacy Qt translation errors; local only."""
import json
from pathlib import Path
from ddtp_build_debian_fallback import INDEX
from ddtp_bind_model_pending_review import digest
from ddtp_correct_fallback_lists_001 import para
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_structure_gate import structure_issues
ROOT=Path(__file__).resolve().parent
SOURCES=('DDTP-legacy-independent-002.json','DDTP-legacy-independent-003.json')
CORRECTIONS={
 'libqt5quick5':('Qt 5 Quick-bibliotek','Qt Quick är en samling tekniker som hjälper utvecklare att skapa intuitiva, moderna och smidiga användargränssnitt av det slag som används alltmer på mobiltelefoner, mediespelare, digitalboxar och andra bärbara enheter.'),
 'qml-module-qtquick-window2':('Qt 5 QML-modul för Window 2','Denna QML-modul innehåller typer för att skapa fönster på toppnivå och få tillgång till skärminformation.'),
 'qml-module-qtqml':('Qt 5 QtQml QML-modul','Denna QML-modul innehåller grundläggande QML-typer.'),
 'qml-module-qtqml-models2':('Qt 5 Models2 QML-modul','Models-modulen tillhandahåller typer som tidigare fanns i Qt Quick-modulen.'),
}
NOTES={
 'libqt5quick5':'Fluid interfaces are rendered smidiga; no unsupported animation claim remains. Device classes and Qt Quick identity retained.',
 'qml-module-qtquick-window2':'Synopsis retains named Window 2 module; top-level window and screen information functions retained.',
 'qml-module-qtqml':'QML-typer compound corrected; exact QtQml module name and basic type scope retained.',
 'qml-module-qtqml-models2':'Models-modulen retains named module identity; prior location in Qt Quick retained.',
}
def build():
 source={r['package']:r for f in SOURCES for r in json.loads((ROOT/f).read_text())}
 out=[]
 release=digest(INDEX/'InRelease')
 for name,(short,second) in CORRECTIONS.items():
  row=source[name]
  first=row['candidate_long'].split('\n .\n')[0]
  long=first+'\n .\n'+para(second)
  issues=structure_issues(row['original_long'],long)
  if issues:raise ValueError((name,issues))
  out.append(dict(row,candidate_short=short,candidate_long=long,local_short=short,
                  structured_candidate_long=long,structured_source_sha256=row['source_sha256'],
                  structured_candidate_sha256=sha(short,long),language_checked=True,
                  second_pass_checked=False,advisory_only=True,
                  signed_release_sha256=release,
                  previous_candidate_sha256=candidate_sha(row),
                  provenance='manual exact-source correction of independent review finding'))
 return out
if __name__=='__main__':
 out=ROOT/'DDTP-legacy-qt-corrected-001-v2.json'
 out.write_text(json.dumps(build(),ensure_ascii=False,indent=2)+'\n')
 print(out,len(build()))
