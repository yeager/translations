#!/usr/bin/env python3
"""Prepare exact local comparisons for library descriptions."""
import sqlite3,json
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate

D={
'python3-pylibacl':(
'Modul för att hantera POSIX.1e-ACL:er (Python 3)',
' pylibacl är ett Python-gränssnitt till biblioteket libacl. Det gör det\n möjligt att hantera de POSIX.1e-kompatibla åtkomstkontrollistor för\n filsystem som finns i vissa operativsystem, däribland GNU/Linux.\n .\n Detta paket innehåller biblioteket för Python 3.',
'Compared Python interface to libacl, POSIX.1e filesystem ACLs and GNU/Linux, Python 3.'),
'php-composer-ca-bundle':(
'Verktygsbibliotek för att hitta sökvägen till systemets CA-paket',
' Biblioteket ca-bundle har brutits ut från Composer.\n .\n Composer hjälper dig att deklarera, hantera och installera beroenden för\n PHP-projekt så att du alltid har rätt programvarumiljö överallt.',
'Compared separate ca-bundle library and Composer dependency management for PHP projects.'),
'libqb-tools':(
'Bibliotek med klient-serverfunktioner med hög prestanda (verktyg)',
' libqb tillhandahåller en uppsättning återanvändbara klient-serverfunktioner\n med hög prestanda. Det erbjuder loggning, spårning, IPC och poll med hög\n prestanda. De ursprungliga funktionerna bröts ut från Corosync-paketet för\n klusterkommunikation för att göra dem tillgängliga för andra projekt.\n .\n Detta paket innehåller verktyget qb-blackbox, som skriver ut de loggar\n som registrerats med libqb:s blackbox-mekanism.',
'Compared reusable client/server logging, tracing, IPC and poll, Corosync origins and qb-blackbox output.'),
'libvulkan-dev':(
'Vulkan-inläsarbibliotek – utvecklingsfiler',
' Inläsaren implementerar huvudbiblioteket för VK. Den hanterar lager och\n drivrutiner. Inläsaren stöder fullt ut användning av flera GPU:er. Som en\n del av detta skickar den API-anrop till rätt drivrutin och rätt lager utifrån\n det valda GPU-objektet.\n .\n Detta paket innehåller filer som behövs för utveckling.',
'Compared Vulkan loader, layer/driver management, multi-GPU and dispatch based on selected GPU, development files.')}
db=sqlite3.connect('file:.ddtp-offline-review/queue.sqlite3?mode=ro',uri=True)
out=[];notes={}
for p,(short,long,note) in D.items():
 rows=db.execute("select item from jobs where package=? and status='manual_required'",(p,)).fetchall()
 assert len(rows)==1,(p,len(rows))
 r=json.loads(rows[0][0]);old=candidate_sha(r)
 r.update(candidate_short=short,candidate_long=long,previous_candidate_sha256=old,advisory_only=True)
 validate(dict(r,language_checked=True))
 out.append(r);notes[p]=note
for name,data in [('DDTP-parent-reviewed-492.json',out),('DDTP-parent-reviewed-492-notes.json',notes)]:
 with Path(name).open('x') as f:json.dump(data,f,ensure_ascii=False,indent=2);f.write('\n')
print('Prepared',len(out))
