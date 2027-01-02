import sqlite3,json,hashlib
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate
D={
'libsort-naturally-perl':(
'Naturlig sortering – sortera lexikografiskt utom numeriska delar',
' Sort::Naturally exporterar två funktioner, nsort och ncmp. De används för att\n implementera idén bakom algoritmen för ”naturlig sortering”. Vid sådan\n sortering jämförs numeriska delsträngar numeriskt och övriga ordtecken\n lexikografiskt.',
'Compared nsort and ncmp, natural sorting algorithm, numerical substrings and lexical comparison of other word characters.'),
'libkf6pty-data':(
'Abstraktion för pseudoterminaler (PTY)',
' Tillhandahåller grundfunktioner för att öppna och stänga ett\n pseudoterminalpar, tilldela den styrande TTY:n, registrera utmp och\n ställa in olika terminalattribut.\n .\n Detta paket innehåller översättningarna',
'Compared pseudo-TTY opening and closing, controlling TTY, utmp registration, terminal attributes and translations.'),
'libedataserverui-1.2-4t64':(
'Verktygsbibliotek för Evolution Data Server',
' Dataservern, kallad ”Evolution Data Server”, ansvarar för att hantera\n kalender- och adressboksinformation.\n .\n Detta paket är ett verktygsbibliotek för användargränssnittet till\n evolution-data-server (UI).',
'Compared Evolution Data Server proper name, calendar and address book management, and UI utility library.'),
'ibus-gtk3':(
'Intelligent Input Bus – stöd för GTK3',
' IBus är ett intelligent inmatningssystem och ett nytt ramverk för\n inmatning i Linux. Det tillhandahåller ett funktionsrikt och\n användarvänligt gränssnitt för inmatningsmetoder. Det kan också hjälpa\n utvecklare att enkelt utveckla inmatningsmetoder.\n .\n Detta paket innehåller GTK3-modulen för inmatningsmetoder.',
'Compared IBus input framework, Linux, input-method interface and development support, GTK3 IM module.')}
db=sqlite3.connect('file:.ddtp-offline-review/queue.sqlite3?mode=ro',uri=True)
out=[];notes={}
for p,(short,long,note) in D.items():
 rows=db.execute("select item from jobs where package=? and status='manual_required'",(p,)).fetchall()
 assert len(rows)==1,(p,len(rows))
 r=json.loads(rows[0][0])
 old=candidate_sha(r)
 r.update(candidate_short=short,candidate_long=long,previous_candidate_sha256=old,advisory_only=True)
 validate(dict(r,language_checked=True))
 out.append(r);notes[p]=note
for name,data in [('DDTP-parent-reviewed-487.json',out),('DDTP-parent-reviewed-487-notes.json',notes)]:
 with Path(name).open('x') as f:json.dump(data,f,ensure_ascii=False,indent=2);f.write('\n')
print('Prepared',len(out))
