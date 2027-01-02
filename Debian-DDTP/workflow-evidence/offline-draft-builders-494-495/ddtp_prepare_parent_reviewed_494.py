#!/usr/bin/env python3
"""Prepare exact local comparisons for application support libraries."""
import sqlite3,json
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate

D={
'virt-viewer':(
'Visning av en virtuell maskins grafiska konsol',
' Konsolen nås med protokollet VNC eller SPICE. Gästsystemet kan anges med\n namn, ID eller UUID. Om gästen inte redan körs kan visaren vänta tills den\n startar innan den försöker ansluta till konsolen. Visaren kan ansluta till\n fjärrvärdar för att hämta konsolinformation och sedan ansluta till\n fjärrkonsolen med samma nätverkstransport.',
'Compared VNC/SPICE, guest name/ID/UUID, waiting for startup and remote host console lookup.'),
'php-psr-cache':(
'Gemensamt gränssnitt för cachebibliotek',
' Detta innehåller alla gränssnitt som definieras av PSR-6.\n .\n Observera att detta inte är en egen cacheimplementation. Det är bara ett\n gränssnitt som beskriver en cacheimplementation. Mer information finns i\n specifikationen.',
'Compared PSR-6 interfaces and distinction between interface and implementation.'),
'java-wrappers':(
'Omslagsskript för Java-körbara filer',
' Skriptfunktioner för Java-program.\n .\n Paketbyggare av Java-program kan använda detta för att identifiera\n Java-körmiljön, hitta jar-filer och tillhandahålla ett enhetligt\n användargränssnitt för felsökning och miljövariabler.',
'Compared wrapper scripts, runtime detection, JAR lookup, debugging and environment variables.'),
'python3-wrapt':(
'Dekoratörer, omslag och dynamisk modifiering för Python',
' Modulen wrapt syftar till att tillhandahålla en transparent objektproxy\n för Python som kan användas som grund för funktionsomslag och dekoratörer.\n .\n Modulen wrapt lägger stor vikt vid korrekthet. Den går därför betydligt\n längre än befintliga mekanismer som functools.wraps() för att säkerställa\n att dekoratörer bevarar möjligheten till introspektion, signaturer och\n typkontroll. Dekoratörer som konstrueras med modulen fungerar i betydligt\n fler scenarier än vanliga dekoratörer och ger mer förutsägbart och\n konsekvent beteende.\n .\n För att minimera overhead används en C-tilläggsmodul för\n prestandakritiska delar. En automatisk reservlösning i ren Python finns för\n system utan kompilator för att bygga C-tillägget.',
'Compared transparent object proxy, wrappers/decorators, introspection/signatures/types, C performance module and pure Python fallback.')}
db=sqlite3.connect('file:.ddtp-offline-review/queue.sqlite3?mode=ro',uri=True)
out=[];notes={}
for p,(short,long,note) in D.items():
 rows=db.execute("select item from jobs where package=? and status='manual_required'",(p,)).fetchall()
 assert len(rows)==1,(p,len(rows))
 r=json.loads(rows[0][0]);old=candidate_sha(r)
 r.update(candidate_short=short,candidate_long=long,previous_candidate_sha256=old,advisory_only=True)
 validate(dict(r,language_checked=True))
 out.append(r);notes[p]=note
for name,data in [('DDTP-parent-reviewed-494.json',out),('DDTP-parent-reviewed-494-notes.json',notes)]:
 with Path(name).open('x') as f:json.dump(data,f,ensure_ascii=False,indent=2);f.write('\n')
print('Prepared',len(out))
