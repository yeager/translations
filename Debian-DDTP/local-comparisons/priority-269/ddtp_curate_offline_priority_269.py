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
EXPECTED_SOURCE = {'python3-cycler': '47bfb38265c39b259027598875d63316a8cd8b2917b0b6168a15162cbc6839cc', 'node-jest-worker': 'b17141f3d241a46844dfda76210756e8b34c25661e099ea5beb0ef933323fc30', 'libxsimd-dev': '8f7a3f584db221d281430d980efde099e17d77e995423e44c60b6a677c4dc246', 'hd-idle': 'd5bee342579e3e2ee08311c9e558e95794db9ddf7fbdc930a99b3c17b57570d1', 'libjunixsocket-java': 'be87aad7c7903fd46922f2792defaf11958bae00e51b76b8355f8db4bdbe67d4', 'libkirigamiaddonsstatefulapp6': 'b84d0ca21f6aed0e97f4b4ad2a475531208e97cd6ac606681c252044a9f1d90d', 'python3-binaryornot': 'f365ee7dc83d9405209c8a7fb19beedbbce69cccaced87d7f63d7e9a29da9d80'}  # gitleaks:allow (public source SHA-256 hashes)
TEXT = {'python3-cycler': ['Sammansättningsbar iterator för namngivna argument (Python 3)', ['När man använder matplotlib och ritar fler än en linje vill man ofta växla mellan en eller flera ritstilar, men ritlogiken kan snabbt bli mycket komplicerad.', "För att lösa detta och enkelt kunna växla mellan godtyckliga 'kwargs' utvecklades klassen `Cycler`, en sammansättningsbar iterator för namngivna argument.", 'Detta paket innehåller Python 3-versionen av Cycler.']], 'node-jest-worker': ['Node.js-modul för parallell körning av tunga uppgifter i underprocesser', ['jest-worker tillhandahåller ett gränssnitt baserat på `Promise`, med minimal overhead och bundna arbetare.', 'Modulen fungerar genom att man anger en absolut sökväg till modulen som ska läsas in i alla underprocesser. Filer med sökvägar relativa till en Node-modul accepteras också. Alla metoder exponeras i föräldraprocessen som promises, så att de kan användas med `await`. Barnprocessernas (arbetarnas) metoder kan vara synkrona eller asynkrona.', 'Modulen har också stöd för bundna arbetare. Att binda en arbetare innebär att samma uppgift, utifrån vissa parametrar, alltid utförs av samma arbetare. Bundna arbetare fungerar genom att använda strängen som metoden `computeWorkerKey` returnerar. Om strängen har använts tidigare för en uppgift köas anropet hos den arbetare som tidigare behandlade uppgiften. Annars utförs det av den första tillgängliga arbetaren och binds sedan till den arbetare som utförde det, så att samma arbetare behandlar det nästa gång. Om du inte har någon preferens för vilken arbetare som utför uppgiften men har definierat en `computeWorkerKey`-metod eftersom du vill binda _vissa_ uppgifter kan du returnera `null` från den.']], 'libxsimd-dev': ['C++-omslag för SIMD-intrinsics', ['SIMD (Single Instruction, Multiple Data) är en funktion hos mikroprocessorer som har funnits i många år. SIMD-instruktioner utför en enda operation på en grupp värden samtidigt och kan därmed påskynda kodkörningen avsevärt. Instruktionerna skiljer sig dock mellan mikroprocessortillverkare och kompilatorer.', 'xsimd erbjuder ett enhetligt sätt för biblioteksutvecklare att använda dessa funktioner. Det gör det möjligt att manipulera grupper av tal med samma aritmetiska operatorer som för enskilda värden. Det tillhandahåller också accelererade implementationer av vanliga matematiska funktioner som arbetar på grupper av värden.', 'Detta paket tillhandahåller biblioteket som enbart består av headerfiler.']], 'hd-idle': ['Stoppa inaktiva [USB]-hårddiskar', ['hd-idle är ett verktyg som stoppar externa diskar efter en tids inaktivitet. Eftersom de flesta externa IDE-diskkapslingar inte stöder inställning av IDE:s inaktivitetstimer behövs ett program som hd-idle för att automatiskt stoppa inaktiva diskar.', 'En varning är på sin plats. Hårddiskar mår inte bra av att starta för ofta. Bärbara datorers diskar är tåligare i detta avseende än stationära datorers, men om du ställer in diskarna på att stanna efter några sekunder kan de skadas med tiden på grund av påfrestningarna på spindelmotorn och lagren vid starten. Tillverkarna verkar rekommendera en minsta inaktivitetstid på 3–5 minuter. Standardvärdet i hd-idle är 10 minuter.']], 'libjunixsocket-java': ['Unix-domänuttag i Java', ['junixsocket är ett Java/JNI-bibliotek som gör det möjligt att använda Unix-domänuttag (AF_UNIX-uttag) från Java. Till skillnad från andra implementationer utökar junixsocket Javas Socket-API (java.net.Socket, java.net.SocketAddress osv.) och stöder även RMI över AF_UNIX. Det kan också användas tillsammans med Connector/J för att ansluta till en lokal MySQL-server via Unix-domänuttag.']], 'libkirigamiaddonsstatefulapp6': ['Biblioteket statefulapp', ['Detta paket innehåller biblioteket statefulapp från kirigami-addons.']], 'python3-binaryornot': ['Kontrollera om en fil är binär eller text (Python 3-modul)', ['Detta Python-paket tillhandahåller en funktion för att kontrollera om en fil är en textfil eller en binärfil. Det använder samma heuristik som file(1) genom att undersöka filens första 1024 byte och kontrollera att alla tecken är utskrivbara.', 'Detta paket innehåller Python 3-modulen.']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check','qa_pending') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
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
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
