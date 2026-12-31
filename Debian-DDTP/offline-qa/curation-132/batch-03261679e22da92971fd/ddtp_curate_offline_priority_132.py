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
EXPECTED_SOURCE = {'libclojure-java': 'b283a933d131c58951ad1aabd61ca158328f71e553fd1e589b0aa331958639d2', 'diceware': '3a4d3ab6ceba3f98c11736b6d3ee547a00c526a4d48f5c0bc94862a4dcf16024', 'owhttpd': '3f14dad393eff5a3e26ca9558025271d1b598b2fcf804b797208d21db4c5f0c1', 'ruby-sass': 'd9af3309628d732fc2143216de98b104adc336854b28a9ea38c38b1f4a20124b', 'lua-dbi-common': 'daf710b6a31623d53b8b18337372eb39f29668366e26d300fca13fd4f8a19a4f', 'node-co': '06a42e296ce04587215dc655db532d156d49bd09724988e4767062dc84577d0c', 'python3-osprofiler': '70f60a906d616f2009fef2efdb5801fcd84cac2331d2d3b1d9e703a30ed7bc96'}  # gitleaks:allow - public source SHA256
TEXT = {'libclojure-java': ('Lisp-dialekt för JVM (bibliotek)', ['Clojure är ett dynamiskt programspråk som riktar sig till Java Virtual Machine. Det är utformat som ett allmänt språk som kombinerar skriptspråkets lättillgänglighet och interaktiva utveckling med en effektiv och robust infrastruktur för flertrådad programmering. Clojure är ett kompilerat språk som kompileras direkt till JVM-bytekod men förblir helt dynamiskt. Alla funktioner som Clojure stöder stöds även vid körning. Clojure ger enkel åtkomst till Java-ramverken, med valfria typangivelser och typinferens, så att anrop till Java kan undvika reflektion.', 'Clojure är en dialekt av Lisp och delar dess filosofi att behandla kod som data samt dess kraftfulla makrosystem. Clojure är huvudsakligen funktionellt och har en rik uppsättning oföränderliga, persistenta datastrukturer. När muterbart tillstånd behövs erbjuder Clojure transaktionsminne i programvara och ett reaktivt Agent-system som ger rena, korrekta och flertrådade konstruktioner.', 'Detta paket innehåller biblioteket.']), 'diceware': ('lösenfrasgenerator från ordlistor', ['Generator för lösenfraser enligt Arnold G. Reinholds förslag på http://diceware.com . Den genererar lösenfraser genom att sammanfoga ord som slumpmässigt valts ur ordlistor.']), 'owhttpd': ('HTTP-demon för åtkomst till 1-Wire-nät', ['1-Wire-bussen är en billig buss med låg hastighet för enheter som vädersensorer, passersystem med mera. Den kan anslutas till systemet via seriella gränssnitt, USB, I2C och andra gränssnitt.', 'HTTP-demon som ger åtkomst till 1-Wire-nät.']), 'ruby-sass': ('föråldrad CSS-kompilator – använd dart-sass i stället', ['Sass gör CSS roligt igen. Sass är en utökning av CSS3 som lägger till nästlade regler, variabler, mixins, selektorarv med mera.', 'Det översätts till välformaterad standard-CSS med kommandoradsverktyget eller ett insticksprogram för ett webbramverk.', 'Ruby Sass bör inte längre användas och kommer inte längre att utvecklas aktivt. Använd sassc eller ruby-sassc i stället.']), 'lua-dbi-common': ('databasgränssnittsbibliotek för Lua – gemensamma filer', ['Lua DBI är ett bibliotek med databasgränssnitt för Lua. Det är utformat för att tillhandahålla ett RDBMS-oberoende API för databashantering. LuaDBI stöder även handtag för förberedda satser, platshållare och bindningsparametrar för alla databasoperationer.', 'Detta paket innehåller de filer som är gemensamma för alla bakändar.', 'Lua DBI är ett bättre alternativ till lua-sql eftersom det stöder förberedda satser.']), 'node-co': ('generatorbaserat kontrollflöde för Node.js och webbläsaren', ['Generatorbaserat kontrollflöde för nodejs och webbläsaren med hjälp av promises, som gör det möjligt att skriva icke-blockerande kod på ett ganska smidigt sätt.', 'Node.js är en händelsebaserad JavaScript-motor på serversidan.']), 'python3-osprofiler': ('profileringsbibliotek för OpenStack – Python 3.x', ['OpenStack består av flera projekt. Varje projekt består i sin tur av flera tjänster. För att behandla en begäran, till exempel att starta en virtuell maskin, använder OpenStack flera tjänster från olika projekt. Om något fungerar för långsamt är det mycket komplicerat att förstå exakt vad som går fel och att hitta flaskhalsen.', 'För att lösa detta problem har ett litet men kraftfullt bibliotek, osprofiler, införts som kan användas av alla OpenStack-projekt och deras Python-klienter. Det kan generera ett spår per begäran som går genom alla berörda tjänster och bygger ett anropsträd (se exemplet på http://pavlovic.me/rally/profiler/).', 'Detta paket innehåller Python 3.x-modulen.'])}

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
