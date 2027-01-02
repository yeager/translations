#!/usr/bin/env python3
"""Prepare exact local comparisons for desktop and Python descriptions."""
import sqlite3,json
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate

D={
'libkf5guiaddons-data':(
'Tillägg till QtGui',
' Qt-komponenter för färger, teckensnitt och text\n .\n Detta paket innehåller delade datafiler.',
'Compared QtGui additions, widgets for colours, fonts and text, and shared data files.'),
'python3-pip':(
'Pakethanteraren för Python',
' pip är pakethanteraren för Python. Den är integrerad med virtualenv, gör inga\n delinstallationer, kan spara paketens tillstånd för att återskapa det, kan\n installera från andra källor än egg-paket och från versionshanteringsarkiv.\n .\n Detta är Python 3-versionen av paketet.',
'Compared virtualenv integration, no partial installs, saved state for replay, non-egg sources and version control repositories; Python 3.'),
'libkimageannotator-common':(
'Bibliotek för bildannotering (gemensamma datafiler)',
' Biblioteket kImageAnnotator innehåller verktyg för att annotera bilder.\n Biblioteket används av projektet ksnip.\n .\n Detta paket tillhandahåller de arkitekturoberoende filer som biblioteket\n använder, inklusive översättningsfilerna.',
'Compared kImageAnnotator, image annotation, ksnip and architecture-independent data including translations.'),
'libkimageannotator-qt6-0':(
'Bibliotek för bildannotering (Qt 6-bibliotek)',
' Biblioteket kImageAnnotator innehåller verktyg för att annotera bilder.\n Biblioteket används av projektet ksnip.\n .\n Detta paket tillhandahåller det delade Qt 6-biblioteket.',
'Compared kImageAnnotator, image annotation, ksnip and the Qt6 shared library.')}
db=sqlite3.connect('file:.ddtp-offline-review/queue.sqlite3?mode=ro',uri=True)
out=[];notes={}
for p,(short,long,note) in D.items():
 rows=db.execute("select item from jobs where package=? and status='manual_required'",(p,)).fetchall()
 assert len(rows)==1,(p,len(rows))
 r=json.loads(rows[0][0]);old=candidate_sha(r)
 r.update(candidate_short=short,candidate_long=long,previous_candidate_sha256=old,advisory_only=True)
 validate(dict(r,language_checked=True))
 out.append(r);notes[p]=note
for name,data in [('DDTP-parent-reviewed-489.json',out),('DDTP-parent-reviewed-489-notes.json',notes)]:
 with Path(name).open('x') as f:json.dump(data,f,ensure_ascii=False,indent=2);f.write('\n')
print('Prepared',len(out))
