#!/usr/bin/env python3
"""Prepare exact local comparisons for desktop support libraries."""
import sqlite3,json
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate

D={
'libdjvulibre-text':(
'Språkstödsfiler för libdjvulibre',
' Språkstödsfiler för biblioteket libdjvulibre vid körning.',
'Compared runtime linguistic support files for libdjvulibre.'),
'libaugeas0':(
'Augeas-bibliotek och API för redigering av konfiguration',
' Augeas är ett verktyg för att redigera konfiguration. Det tolkar\n konfigurationsfiler i deras ursprungliga format och omvandlar dem till ett\n träd. Konfigurationsändringar görs genom att manipulera trädet och spara\n det i de ursprungliga konfigurationsfilerna.\n .\n Omvandlingen försöker så långt som möjligt bevara kommentarer och\n formateringsdetaljer. Den styrs av definitioner av så kallade linser\n (”lenses”), som beskriver filformatet och omvandlingen till ett träd.',
'Compared parsing native configuration formats into a tree, saving changes, preserving comments and formatting, and lens definitions.'),
'layer-shell-qt':(
'Insticksprogram för Waylands wl-layer-shell-protokoll',
' Qt-komponent som låter program använda Waylands wl-layer-shell-protokoll.\n .\n Detta paket innehåller insticksprogrammet.',
'Compared Qt component, exact Wayland protocol identifier and plugin package.'),
'libplasmaactivities-data':(
'Kärnkomponenter för KDE:s aktivitetssystem – delat bibliotek',
' När en användare arbetar vid en dator finns tre huvudsakliga områden med\n sammanhangsinformation som kan påverka systemets beteende: vem användaren\n är, var användaren befinner sig och vad användaren gör. Aktiviteter\n handlar om det sista.\n .\n Detta paket innehåller de arkitekturoberoende filerna för biblioteket.',
'Compared the three contextual areas, Activities focus on user actions, and architecture-independent library files.')}
db=sqlite3.connect('file:.ddtp-offline-review/queue.sqlite3?mode=ro',uri=True)
out=[];notes={}
for p,(short,long,note) in D.items():
 rows=db.execute("select item from jobs where package=? and status='manual_required'",(p,)).fetchall()
 assert len(rows)==1,(p,len(rows))
 r=json.loads(rows[0][0]);old=candidate_sha(r)
 r.update(candidate_short=short,candidate_long=long,previous_candidate_sha256=old,advisory_only=True)
 validate(dict(r,language_checked=True))
 out.append(r);notes[p]=note
for name,data in [('DDTP-parent-reviewed-490.json',out),('DDTP-parent-reviewed-490-notes.json',notes)]:
 with Path(name).open('x') as f:json.dump(data,f,ensure_ascii=False,indent=2);f.write('\n')
print('Prepared',len(out))
