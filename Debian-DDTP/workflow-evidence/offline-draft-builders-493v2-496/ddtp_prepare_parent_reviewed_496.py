#!/usr/bin/env python3
"""Prepare exact local comparisons for remaining eligible descriptions."""
import sqlite3,json
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate

D={
'ruby-test-unit':(
'Enhetstestramverk för Ruby',
' Test::Unit (test-unit) är ett enhetstestramverk för Ruby som bygger på\n xUnit-principer. Det gör det möjligt att skriva tester, kontrollera resultat\n och automatisera testning i Ruby.\n .\n Observera att denna version av Test::Unit åsidosätter den version som\n eventuellt levereras med Ruby-tolken.',
'Compared xUnit principles, writing tests, checking results, automation and overriding bundled Test::Unit.'),
'krdp':(
'KDE:s RDP-server med en inställningsmodul för Plasma',
' Paketet innehåller både en RDP-server och en systeminställningsmodul för\n att konfigurera en RDP-server.',
'Compared RDP server and Plasma system settings module.'),
'libgssapi3t64-heimdal':(
'Heimdal Kerberos – bibliotek med GSSAPI-stöd',
' Heimdal är en fri implementation av Kerberos 5 som syftar till att vara\n kompatibel med MIT Kerberos.\n .\n Detta paket innehåller biblioteket för GSSAPI-stöd.',
'Compared free Kerberos 5 implementation, MIT compatibility goal and GSSAPI support library.')}
db=sqlite3.connect('file:.ddtp-offline-review/queue.sqlite3?mode=ro',uri=True)
out=[];notes={}
for p,(short,long,note) in D.items():
 rows=db.execute("select item from jobs where package=? and status='manual_required'",(p,)).fetchall()
 assert len(rows)==1,(p,len(rows))
 r=json.loads(rows[0][0]);old=candidate_sha(r)
 r.update(candidate_short=short,candidate_long=long,previous_candidate_sha256=old,advisory_only=True)
 validate(dict(r,language_checked=True))
 out.append(r);notes[p]=note
for name,data in [('DDTP-parent-reviewed-496.json',out),('DDTP-parent-reviewed-496-notes.json',notes)]:
 with Path(name).open('x') as f:json.dump(data,f,ensure_ascii=False,indent=2);f.write('\n')
print('Prepared',len(out))
