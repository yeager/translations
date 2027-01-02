#!/usr/bin/env python3
"""Prepare exact local comparisons for desktop libraries and applications."""
import sqlite3,json
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate

D={
'libpackagekitqt6-2':(
'Bibliotek för åtkomst till PackageKit med Qt 6',
' PackageKit gör det möjligt att utföra enkla uppgifter för programhantering\n via ett DBus-gränssnitt, till exempel att uppdatera cachen, uppdatera,\n installera och ta bort programvarupaket eller söka efter multimediekodekar\n och filhanterare.\n .\n Detta paket tillhandahåller ett bibliotek för åtkomst till PackageKit med\n Qt 6.',
'Compared PackageKit software management via D-Bus, cache, packages, codecs and file handlers, Qt 6 library.'),
'audacity-data':(
'Snabb plattformsoberoende ljudredigerare (data)',
' Audacity är en flerspårsredigerare för ljud för Linux/Unix, macOS och\n Windows. Den är utformad för enkel inspelning, uppspelning och redigering\n av digitalt ljud. Audacity har digitala effekter och verktyg för\n spektrumanalys. Redigeringen är mycket snabb och ger obegränsade möjligheter\n att ångra och göra om.\n .\n Audacity 4 använder ett Qt 6-baserat gränssnitt och inför en ny modell för\n klippredigering. De flesta arbetsflöden från Audacity 3 är fortfarande\n tillgängliga.\n .\n Detta paket innehåller de arkitekturoberoende datafilerna.',
'Compared supported platforms, multitrack audio functions, effects, undo/redo, Qt6 and Audacity 4 clip editing and architecture-independent data.'),
'libzxing4':(
'C++-portering av ZXing-biblioteket (biblioteksfiler)',
' ZXing-C++ (”zebra crossing”) är ett bibliotek med öppen källkod för\n bearbetning av streckkoder i bilder, med stöd för flera 1D- och\n 2D-format. Det är implementerat i C++.\n .\n Det porterades ursprungligen från Java-biblioteket ZXing men har\n utvecklats vidare och har nu många förbättringar av kör- och\n detekteringsprestanda. Det kan både läsa och skriva streckkoder i ett\n antal format: QR Code, DataMatrix, Aztec, PDF417, EAN/UPC,\n DataBar, Code 39, Code 93, Code 128, Codabar, ITF med flera.\n .\n Detta paket tillhandahåller biblioteksfiler för zxing-cpp.',
'Compared ZXing-C++ origins, runtime/detection improvements, read/write support and full barcode format list.'),
'libgnome-desktop-3-21':(
'Verktygsbibliotek för GNOME-skrivbordet – GTK 3-version',
' Detta bibliotek tillhandahåller olika verktygsfunktioner som används i flera\n delar av GNOME-skrivbordet men vars API inte är tillräckligt stabilt för\n att ingå i kärnbibliotek som GLib och GTK.\n .\n Detta paket tillhandahåller ett äldre GTK 3-baserat bibliotek med\n funktioner som liknar en kombination av libgnome-bg-4-2t64 och\n libgnome-desktop-4-2t64 för kompatibilitet med äldre GNOME-komponenter.',
'Compared GNOME utility functions, API stability, GTK3 legacy compatibility and both exact library identifiers.')}
db=sqlite3.connect('file:.ddtp-offline-review/queue.sqlite3?mode=ro',uri=True)
out=[];notes={}
for p,(short,long,note) in D.items():
 rows=db.execute("select item from jobs where package=? and status='manual_required'",(p,)).fetchall()
 assert len(rows)==1,(p,len(rows))
 r=json.loads(rows[0][0]);old=candidate_sha(r)
 r.update(candidate_short=short,candidate_long=long,previous_candidate_sha256=old,advisory_only=True)
 validate(dict(r,language_checked=True))
 out.append(r);notes[p]=note
for name,data in [('DDTP-parent-reviewed-491.json',out),('DDTP-parent-reviewed-491-notes.json',notes)]:
 with Path(name).open('x') as f:json.dump(data,f,ensure_ascii=False,indent=2);f.write('\n')
print('Prepared',len(out))
