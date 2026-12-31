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
EXPECTED_SOURCE = {'tuxpaint': 'a4f8739f09d62d0b1acf5366bc494d27e73154d7f375524d37911d8195a3a993', 'libboost-regex1.92-dev': 'd4bdae1541850dda0810fa0aae98d6fd1440a58c46f20d9d3570b2ba8bc061cd', 'jdupes': '0e02b6266cb653cfd3d13b1337a7d071c97abef20ae8a0c14f687a17c4a27b14'}  # gitleaks:allow - public source SHA256
TEXT = {'tuxpaint': ('ritprogram för små barn', ['Tux Paint är avsett att vara ett enkelt ritprogram för små barn. Det är inte tänkt som ett allmänt ritverktyg. Det ska vara roligt och lätt att använda. Ljudeffekter och en tecknad figur hjälper användaren att förstå vad som händer och håller barnen underhållna.', 'Tux Paint kan utökas. Penslar och former för ”gummistämplar” kan läggas till och tas bort. En lärare kan exempelvis lägga till en samling djurformer och be eleverna rita ett ekosystem. Varje form kan ha ett ljud som spelas upp och fakta i text som visas när barnet väljer formen.', 'Det finns ingen direkt åtkomst till datorns underliggande komplexitet. Den aktuella bilden bevaras när programmet avslutas och visas igen när det startas. För att spara bilder behöver man varken skapa filnamn eller använda tangentbordet. En bild öppnas genom att välja den bland miniatyrbilder.']), 'libboost-regex1.92-dev': ('bibliotek för reguljära uttryck för C++', ['Detta paket ingår i samlingen Boost C++ Libraries.', 'Reguljära uttryck är en form av mönstermatchning som ofta används vid textbearbetning. Många användare känner igen dem från Unix-verktygen grep, sed och awk samt programmeringsspråket Perl, som alla använder reguljära uttryck i stor utsträckning. Traditionellt har C++-användare varit begränsade till POSIX C-API:erna för hantering av reguljära uttryck. Även om regex tillhandahåller dessa API:er är de inte det bästa sättet att använda biblioteket. Regex kan exempelvis hantera strängar med breda tecken eller sök- och ersättningsoperationer på ett sätt som liknar sed eller Perl, vilket traditionella C-bibliotek inte kan.']), 'jdupes': ('identifiera och radera dubblettfiler eller skapa länkar till dem', ['jdupes är ett program baserat på fdupes. Huvudmålet är att identifiera dubblettfiler och utföra åtgärder på dem. Jämfört med fdupes har jdupes ändrats och förbättrats avsevärt.', 'Det främsta skälet att använda jdupes är hastigheten. Vid tester på olika datamängder var jdupes i genomsnitt över sju gånger snabbare än fdupes-1.51.', 'Koden i jdupes är skriven med högsta prioritet på att undvika dataförlust. Om ett val måste göras mellan att vara aggressiv eller försiktig väljs alltid försiktighet.', 'jdupes innehåller funktioner som saknas i fdupes, till exempel deduplicering på blocknivå i btrfs och kontroll över vilken fil som behålls när en grupp matchande filer automatiskt raderas. jdupes tvekar inte att ta bort funktioner av ringa värde. Ett exempel är växeln -1 som skrev ut alla matchningar i en grupp på en rad. Den befanns oanvändbar i verkliga tester och togs därför bort.', 'jdupes kan omvandla dubblettfiler till hårda länkar eller relativa mjuka länkar. Det är användbart i flera sammanhang, exempelvis i Debian-paketering, för att skapa relativa symboliska länkar till många dubblettfiler. Det ersätter då kommandona rdfind och symlinks, som används för samma ändamål när man löser problemet duplicate-files i lintian.', 'Paket byggda för Linux har stöd för filsystemet btrfs.'])}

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
  if name == 'kde-config-screenlocker':
   parts = long.split('\n .\n')
   parts[3] = (' Information om PAM finns på dess webbplats\n'
               '       http://www.kernel.org/pub/linux/libs/pam/\n'
               ' Trots webbadressen är informationen inte specifik för Linux.')
   long = '\n .\n'.join(parts)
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
    db.execute("INSERT OR IGNORE INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?)",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
