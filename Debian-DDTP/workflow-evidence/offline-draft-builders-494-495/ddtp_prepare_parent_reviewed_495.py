#!/usr/bin/env python3
"""Prepare exact local comparisons for media and desktop libraries."""
import sqlite3,json
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate

D={
'libcddb2':(
'Bibliotek för åtkomst till CDDB-data – körningsfiler',
' libcddb är ett C-bibliotek för åtkomst till information om ljud-cd på en\n CDDB-server\n .\n Det går att söka i databasen efter matchande cd-skivor, hämta detaljerad\n information om en skiva och skicka nya cd-poster till databasen. Det stöder\n både det egna CDDB-protokollet och tunnling av frågan över HTTP. HTTP-proxy\n stöds också. Det har även ett cachesystem.\n .\n Detta paket innehåller körningsbiblioteket som behövs för att köra program\n med libcddb-stöd.',
'Compared CDDB audio CD queries, detailed information and submissions, HTTP tunneling/proxy and cache.'),
'libgmic1':(
'GREYC’s Magic for Image Computing – delat bibliotek',
' G’MIC är ett öppet och fullfjädrat ramverk för bildbehandling som\n erbjuder flera olika användargränssnitt för att konvertera, manipulera,\n filtrera och visualisera generiska bilddata, från endimensionella\n skalärsignaler till flerspektrala volymsekvenser i tre dimensioner över tid.\n .\n Detta paket innehåller det delade biblioteket.',
'Compared G’MIC interfaces, conversion/manipulation/filtering/visualization and 1D through 3D+t multi-spectral data.'),
'python3-redis':(
'Python-bindningar för Redis, en beständig nyckel-värde-databas',
' Redis är en nyckel-värde-databas i likhet med memcache, men datamängden är\n beständig. Redis har dessutom inbyggt stöd för att atomärt manipulera och\n fråga datastrukturer som listor och mängder.\n .\n Datamängden lagras helt i minnet och skrivs regelbundet till disk.\n .\n Detta paket innehåller Python-bindningarna för Redis.',
'Compared persistence, atomic data structures, memory and periodic disk flush, Python bindings.'),
'python3-ewmh':(
'Python-gränssnitt till EWMH-kompatibla fönsterhanterare (Python 3)',
' python-ewmh är en implementation helt i Python (100 %) av protokollet EWMH\n (Extended Window Manager Hints), som kan användas för att fråga och styra\n EWMH-kompatibla fönsterhanterare.\n .\n Detta paket installerar biblioteket för Python 3.',
'Compared pure Python EWMH implementation, expanded protocol name, querying and controlling window managers, Python 3.')}
db=sqlite3.connect('file:.ddtp-offline-review/queue.sqlite3?mode=ro',uri=True)
out=[];notes={}
for p,(short,long,note) in D.items():
 rows=db.execute("select item from jobs where package=? and status='manual_required'",(p,)).fetchall()
 assert len(rows)==1,(p,len(rows))
 r=json.loads(rows[0][0]);old=candidate_sha(r)
 r.update(candidate_short=short,candidate_long=long,previous_candidate_sha256=old,advisory_only=True)
 validate(dict(r,language_checked=True))
 out.append(r);notes[p]=note
for name,data in [('DDTP-parent-reviewed-495.json',out),('DDTP-parent-reviewed-495-notes.json',notes)]:
 with Path(name).open('x') as f:json.dump(data,f,ensure_ascii=False,indent=2);f.write('\n')
print('Prepared',len(out))
