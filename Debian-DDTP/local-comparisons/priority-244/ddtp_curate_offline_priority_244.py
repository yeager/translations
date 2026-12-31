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
EXPECTED_SOURCE = {'elpa-boxquote': '7392525406001b98b4e282938d8094df7dbe44e18a61da2333da92c85649187a', 'libpodofo0.9.8t64': '750fff455a02bf855f217dd74d92c471b423719d2fd8f5ece3a73d41c2a66a57', 'elpa-eproject': '16fd34bdaaa90c5424250fbac360aad03a462bdb34f9585799f03b715a1e0750', 'elpa-tabbar': '520126d885304d08e23050e9a35b99ef71c28165a586a81f68523a5d67fc87d8', 'elpa-bar-cursor': '19c5417b427d63c65a4542686e29c8da3722a57f5dd62e0e38539120f9c29e8c', 'elpa-initsplit': '6e28b8611f62b12442e7319a57939f010156c9aaf76ac91df969945578626dad', 'postgresql-common-dev': 'df30e98b5faf2f0eb1de90a8a28a4d2ea1922b544a4179a3432693b729bf0ae2'}
TEXT = {'elpa-boxquote': ['Citera text i Emacs med en halv ruta', ['boxquote tillhandahåller en uppsättning funktioner för att citera text med en stil som delvis ramar in vänster sida av ett textområde. Stilen kan användas för att visa externt infogad text eller exempelkod.', ',----\n| Standardstilen ser ut så här.\n`----', 'Det finns ett antal funktioner för att citera en region, en buffert, ett stycke och en defun. Det finns också funktioner för att citera text när den hämtas in, antingen genom att infoga innehållet i en annan fil eller genom att klistra in text i den aktuella bufferten.']], 'libpodofo0.9.8t64': ['PoDoFo – bibliotek för arbete med PDF-filformatet', ['PoDoFo är ett fritt och portabelt C++-bibliotek som innehåller klasser för att parsa PDF-filer och ändra deras innehåll i minnet. Ändringarna kan enkelt skrivas tillbaka till disken. Parsern kan också användas för att extrahera information från en PDF-fil, till exempel i en PDF-visare. Förutom parsning innehåller PoDoFo även mycket enkla klasser för att skapa egna PDF-filer. Alla klasser är dokumenterade, så det är enkelt att börja skriva egna program med PoDoFo.']], 'elpa-eproject': ['Tilldela filer till Emacs-projekt programmässigt', ['Eproject är ett mindre läge som gör det möjligt att gruppera relaterade filer som projekt. Det strävar efter att vara så diskret som möjligt. Inga nya filer skapas eller behöver finnas på disken, och buffertar som inte ingår i ett projekt påverkas inte på något sätt. Där ”auto-mode-alist” aktiverar MODE för FILE-REGEX aktiverar Eproject PROJECT-TYPE för FILES-IN-DIRECTORY när PROJECT-TYPE-DEFINITION är sant. Det skapar också en anpassningsbar hook som körs varje gång en fil som tillhör ett projekt öppnas.']], 'elpa-tabbar': ['Mindre Emacs-läge som visar en flikrad längst upp', ['Det här biblioteket tillhandahåller det globala mindre läget Tabbar som visar en flikrad i Emacs rubrikrad. Klicka på en flik för att välja den. Tre knappar visas på vänster sida av flikraden i följande ordning, ”hem”, ”rulla åt vänster” och ”rulla åt höger”. Knappen ”hem” används för att ändra något på flikraden. Knapparna för att rulla åt vänster och höger används för att rulla flikarna horisontellt. Flikarna kan grupperas för att hålla flera uppsättningar flikar samtidigt. Endast en grupp visas på flikraden, och knappen ”hem” används för att växla mellan flikgrupperna.', 'Musen är vanligtvis det föredragna sättet att arbeta med flikraden, men den kan också användas med tangentbordet.']], 'elpa-bar-cursor': ['Byt blockmarkören i Emacs till en streckmarkör', ['Ett enkelt paket för att byta blockmarkören till en streckmarkör. I överskrivningsläge ändras streckmarkören tillbaka till en blockmarkör. Detta är ett globalt mindre läge.']], 'elpa-initsplit': ['Kod för att dela upp anpassningar i olika filer', ['Med det här paketet kan du dela upp Emacs-anpassningar, som ställts in via M-x customize, i olika filer utifrån variablernas namn.']], 'postgresql-common-dev': ['Verktyg för att bygga tillägg för flera PostgreSQL-versioner', ['Paketet postgresql-server-dev-all tillhandahåller skriptet pg_buildext för att förenkla paketering av ett PostgreSQL-tillägg som stöder flera huvudversioner av produkten, samt dh_make_pgxs som bygger en mall för debian/-källpaketskatalogen utifrån pg_buildext.', 'PostgreSQL är ett fullfjädrat objektrelationellt databashanteringssystem. Det stöder en stor del av SQL-standarden och är utformat för att kunna utökas av användarna i många avseenden. Dess funktioner omfattar ACID-transaktioner, främmande nycklar, vyer, sekvenser, underfrågor, utlösare, yttre sammanfogningar, samtidighetskontroll med flera versioner samt användardefinierade typer och funktioner.']]}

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
  def format_paragraph(p):
   if p.startswith(',----'): return '\n'.join('  '+line for line in p.splitlines())
   lines=p.splitlines()
   return '\n'.join(textwrap.fill(line,79,initial_indent='  ' if i else ' ',subsequent_indent='   ' if i else ' ',break_long_words=False,break_on_hyphens=False) for i,line in enumerate(lines))
  long = '\n .\n'.join(format_paragraph(p) for p in paras)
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
