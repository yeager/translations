#!/usr/bin/env python3
"""Prepare exact local comparisons for accessibility and library descriptions."""
import sqlite3,json
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate

D={
'kmag':(
'Verktyg för att förstora skärmen',
' KDE:s verktyg för att förstora skärmen.\n .\n Med KMagnifier kan du förstora en del av skärmen på samma sätt som du\n använder ett förstoringsglas för att läsa liten text i en tidning eller\n förstora ett fotografi. Programmet är användbart för många, från forskare,\n konstnärer och webbdesigner till personer med nedsatt syn.\n .\n Detta paket ingår i KDE:s tillgänglighetsmodul.',
'Compared screen magnification, lens analogy, intended users and KDE accessibility module.'),
'libegl-dev':(
'Leverantörsneutralt GL-dispatchbibliotek – EGL-utvecklingsfiler',
' Detta är en implementation av det leverantörsneutrala dispatchlagret för att\n fördela OpenGL API-anrop mellan flera leverantörer per skärm.\n .\n Detta paket tillhandahåller utvecklingsmiljön för att kompilera program\n mot EGL-biblioteket.',
'Compared vendor-neutral dispatch, OpenGL calls per screen and EGL development environment.'),
'libfm-gtk-data':(
'Stöd för filhantering (gemensamma data för GTK+-biblioteket)',
' LibFM tillhandahåller filhanteringsfunktioner byggda ovanpå Glib/GIO och\n erbjuder ett praktiskt API på högre nivå.\n .\n Detta paket innehåller de gemensamma datafilerna för GTK+-biblioteket.',
'Compared LibFM file management, Glib/GIO higher-level API and GTK+ common data.'),
'python3-pytz':(
'Python 3-version av Olsons tidszonsdatabas',
' python3-pytz gör Olsons tidszonsdatabas tillgänglig i Python. Biblioteket\n möjliggör noggranna och plattformsoberoende tidszonsberäkningar i Python.\n Det löser också problemet med tvetydiga tidpunkter när sommartiden slutar,\n vilket beskrivs närmare i Pythons biblioteksreferens\n (datetime.tzinfo).\n .\n Detta paket innehåller Python 3-versionen av biblioteket.',
'Compared Olson timezone database, cross-platform calculations, ambiguous daylight-saving transitions and datetime.tzinfo.')}
db=sqlite3.connect('file:.ddtp-offline-review/queue.sqlite3?mode=ro',uri=True)
out=[];notes={}
for p,(short,long,note) in D.items():
 rows=db.execute("select item from jobs where package=? and status='manual_required'",(p,)).fetchall()
 assert len(rows)==1,(p,len(rows))
 r=json.loads(rows[0][0]);old=candidate_sha(r)
 r.update(candidate_short=short,candidate_long=long,previous_candidate_sha256=old,advisory_only=True)
 validate(dict(r,language_checked=True))
 out.append(r);notes[p]=note
for name,data in [('DDTP-parent-reviewed-493.json',out),('DDTP-parent-reviewed-493-notes.json',notes)]:
 with Path(name).open('x') as f:json.dump(data,f,ensure_ascii=False,indent=2);f.write('\n')
print('Prepared',len(out))
