#!/usr/bin/env python3
"""Prepare exact local source comparisons for four desktop descriptions."""
import sqlite3,json
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate

D={
'dolphin':(
'Filhanterare',
' Dolphin är KDE:s filhanterare för att navigera och bläddra bland innehållet på\n hårddiskar, USB-minnen, SD-kort med mera. Det går enkelt och snabbt att\n skapa, flytta och ta bort filer och mappar.\n .\n Funktionerna omfattar:\n   Anpassningsbara sidopaneler\n   Navigering med sökvägsvisning\n   Visningsegenskaper som sparas för varje mapp\n   Delade vyer\n   Integrerad terminal\n   Transparent nätverksåtkomst\n   Möjlighet att ångra och göra om\n   Betyg, kommentarer och taggar',
'Compared KDE file browsing and operations, all eight features including breadcrumbs, split views and network transparency.'),
'libkf5completion5':(
'Komponenter med avancerad automatisk komplettering.',
' KCompletion tillhandahåller komponenter med avancerat stöd för komplettering\n samt en kompletteringsklass på lägre nivå som kan användas med egna\n komponenter.',
'Compared advanced completion widgets and lower-level class for custom widgets.'),
'libqt5texttospeech5':(
'Qt-talbibliotek – bibliotek',
' QtSpeech tillhandahåller stöd för talsyntes och taligenkänning i Qt-program.\n .\n Detta paket innehåller QtSpeech-biblioteken.',
'Compared QtSpeech support for text-to-speech and speech recognition, and package contents.'),
'libkf5auth-data':(
'Abstraktion för systempolicy och autentiseringsfunktioner',
' KAuth är ett ramverk som låter program utföra åtgärder som en privilegierad\n användare.\n .\n KAuth ingår i KDE Frameworks 5.\n .\n Detta paket innehåller datafiler.',
'Compared KAuth framework, privileged user actions, KDE Frameworks 5 and data files.')}
db=sqlite3.connect('file:.ddtp-offline-review/queue.sqlite3?mode=ro',uri=True)
out=[];notes={}
for p,(short,long,note) in D.items():
 rows=db.execute("select item from jobs where package=? and status='manual_required'",(p,)).fetchall()
 assert len(rows)==1,(p,len(rows))
 r=json.loads(rows[0][0]);old=candidate_sha(r)
 r.update(candidate_short=short,candidate_long=long,previous_candidate_sha256=old,advisory_only=True)
 validate(dict(r,language_checked=True))
 out.append(r);notes[p]=note
for name,data in [('DDTP-parent-reviewed-488.json',out),('DDTP-parent-reviewed-488-notes.json',notes)]:
 with Path(name).open('x') as f:json.dump(data,f,ensure_ascii=False,indent=2);f.write('\n')
print('Prepared',len(out))
