#!/usr/bin/env python3
"""Correct eleven source-compared drafts, then run all local QA tools."""
import hashlib
import json
import subprocess
import sys
import textwrap
import time
from ddtp_offline_review import ROOT, SPOOL, connect
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

# Exact source revisions and source-compared translations.
EXPECTED_SOURCE = {'mate-control-center-common': 'f7f5173a086882a3f011cf6c9753cfd23f64ea50d4c340108befb605a7166cfd', 'python3-cherrypy3': '145251a699f997eb9f916c0617a5c3da56ae7275fc2a320c2c4c56def94f33d1', 'python3-dill': '351dcf46214c4ed63d727c9bd8d958bfa19a84546d59ce5f45e64d3f39074e0f', 'gnome-shell-extensions': 'fbf3edef8746c49c812ee0d6a1ee7c32893be446997085062f4b24a4b29a24f5', 'odbc-mariadb': '599dff8c36760e7de616770bd559492199102091eda8bb704f1ade9029bf3fb1', 'libparse-edid-perl': '64fe4f1d4061c98ed60521a0176856113cf81e0f1fb85d94fbd2a068d114ca69', 'virt-viewer': '6bdf85b95d25b0318e8e632c2164b16b6feaf1e981700cfcb6728f92b8a288a5', 'libtextutils-cmark-rc-copy0': '9b225747ff2c5b6e94b33d600f2796884e8585a1abd6dcb32fadc811d0748cf7'}
TEXT = {'mate-control-center-common': ['Verktyg för att konfigurera MATE-skrivbordet (gemensamma filer)', ['MATE-kontrollcentret innehåller konfigurationsappletar för MATE-skrivbordet som gör det möjligt att ställa in hjälpmedelsfunktioner, skrivbordsfonter, tangentbords- och musegenskaper, ljudinställningar, skrivbordstema och bakgrund, egenskaper för användargränssnittet, skärmupplösning och andra MATE-parametrar.', 'Detta paket innehåller de arkitekturoberoende filerna för MATE-kontrollcentret.']], 'python3-cherrypy3': ['Python-ramverk för webbutveckling – Python 3-modul', ['CherryPy är ett Python-anpassat, objektorienterat ramverk för webbutveckling. Det ger en grund för att skriva komplexa webbaserade applikationer med små eller inga kunskaper om de underliggande protokollen. CherryPy gör det möjligt att bygga webbapplikationer ungefär som vilket annat objektorienterat Python-program som helst. Detta ger vanligtvis mindre källkod på kortare utvecklingstid.', 'CherryPy följer den senaste utvecklingen inom webbutveckling med Python. Det har en medföljande WSGI-server och kan integreras med andra mekanismer för dirigering av förfrågningar, såsom Routes. CherryPy kan köras som en fristående applikation eftersom det tillhandahåller en egen HTTP-server. Det kan också konfigureras bakom en annan HTTP-server, såsom Apache, eller med mod_python.', 'Detta paket innehåller Python 3-modulen cherrypy.']], 'python3-dill': ['Serialisera nästan hela Python 3', ['Dill utökar Python 3:s modul ”pickle” för serialisering och deserialisering av Python 3-objekt till de flesta inbyggda Python 3-typerna. Dill ger användaren samma gränssnitt som modulen ”pickle” och innehåller även ytterligare funktioner. Förutom att serialisera Python 3-objekt ger Dill möjlighet att spara tillståndet för en tolksession med ett enda kommando. Dill kan användas för att lagra Python 3-objekt i en fil, men används främst för att skicka Python 3-objekt över nätverket som en byteström.']], 'gnome-shell-extensions': ['Tillägg som utökar funktionaliteten i GNOME Shell', ['GNOME Shell kan utökas med hjälp av tillägg. Det här paketet innehåller alla officiella GNOME Shell-tillägg.', 'Detta är ett tomt övergångspaket som sannolikt kommer att tas bort i framtiden.']], 'odbc-mariadb': ['ODBC-drivrutin för MariaDB', ['Detta paket innehåller en drivrutin som gör det möjligt för ODBC-kompatibla program att komma åt MariaDB-databaser. ODBC är ett abstraktionslager som gör det möjligt för program som är skrivna för det lagret att komma åt databaser på ett sätt som är relativt oberoende av det specifika databashanteringssystemet.']], 'libparse-edid-perl': ['Parser för utökade bildskärmsidentifieringsdata (EDID)', ['Perl-modulen Parse::EDID tillhandahåller några funktioner för att analysera binära datastrukturer för Extended Display Identification Data.', 'Extended Display Identification Data (EDID) är ett metadataformat för bildskärmsenheter som beskriver deras kapacitet för en videokälla. Dataformatet definieras i en standard som publicerats av Video Electronics Standards Association (VESA).', 'Den här modulen hjälper till att analysera bildskärmsenheters kapacitet från Perl-skript.']], 'virt-viewer': ['Visning av den grafiska konsolen för en virtuell maskin', ['Konsolen nås med hjälp av VNC- eller SPICE-protokollet. Gästen kan anges med sitt namn, ID eller UUID. Om gästen inte redan körs kan visaren uppmanas att vänta tills den startar innan den försöker ansluta till konsolen. Visaren kan ansluta till fjärrvärdar för att hämta konsolinformationen och sedan även ansluta till fjärrkonsolen med samma nätverkstransport.']], 'libtextutils-cmark-rc-copy0': ['KDE-tillägg för texthantering – CommonMark-bibliotek', ['KTextAddons är en samling bibliotek med texttillägg som utvecklats av KDE-gemenskapen.', 'Den här samlingen bibliotek erbjuder funktioner som autokorrigering, uppläsning av text, grammatikkontroll, textöversättning och stöd för uttryckssymboler.', 'Paketet tillhandahåller CommonMark-biblioteket.']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','assistant_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
  if not row:
   continue
  source, old, raw, rank, release = row
  item = json.loads(raw)
  if sha(item['original_short'],item['original_long']) != source or candidate_sha(item) != old:
   raise ValueError('Revision mismatch: '+name)
  long = '\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in paras)
  revised = dict(item,candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=False,advisory_only=True)
  validate(revised)
  if structure_issues(item['original_long'],long) or issues(revised):
   raise ValueError('Language gate: '+name+' '+str(issues(revised)))
  selected.append((name,source,old,revised,rank,release))
 if not selected:
  return
 rows=[r[3] for r in selected]
 token=hashlib.sha256(json.dumps(rows,sort_keys=True,ensure_ascii=False).encode()).hexdigest()[:20]
 batch=SPOOL/('batch-'+token+'.json')
 if not batch.exists():
  batch.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(batch)],check=True,cwd=ROOT,timeout=900)
 report=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
 assert report['batch_sha256']==hashlib.sha256(batch.read_bytes()).hexdigest()
 checks={r['package']:r for r in report['rows']}
 with db:
  for name,source,old,item,rank,release in selected:
   q=checks[name]; new=candidate_sha(item)
   if not q['all_five_reports_current'] or q['lint_errors'] or q['candidate_sha256']!=new or q['source_sha256']!=source:
    print(name,'QA rejected',flush=True)
    continue
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','assistant_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
