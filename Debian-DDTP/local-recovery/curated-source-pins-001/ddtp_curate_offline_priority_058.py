#!/usr/bin/env python3
"""Correct six source-compared drafts, then run all local QA tools."""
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

# Exact source revisions used for this curated batch.
EXPECTED_SOURCE = {'gh': '1ed64e3840cfb5a33c2f1d11627298a9d362302f59382678962401e345d10657', 'python3-coloredlogs': '96ad8cc31406a2e3826b6f0f09b876e6fc7e44caa8334bc5ee67f61aa17e55de', 'libspice-client-glib-2.0-8': '46106dbe1b1aaf1e769a821bb10e41c7ab02c36340a1e4b63df5ec4c1a196907', 'wine32': '4401bbd9f5571560bcdffefd08b4c50b5552679b4357a6ae9fe7c103ea37641f', 'fonts-vlgothic': '2558425926ec55ae1fd236293543d0cfa37f7679b797b25748c80a0c4e536a18', 'libjs-lunr': '4b7a40c27dd84400a00763a95ad8bf3cd13a63709cad0873b7baaa5f95dd818c', 'libraw25': '626a03cdf1f000313a260fff68d1e2927b48211ad0514a59e8d3b93e7654d30d'}  # gitleaks:allow - public source SHA256 digests

TEXT = {
 'gh': ('GitHub CLI, GitHubs officiella kommandoradsverktyg', [
  'GitHub CLI "gh" är GitHub på kommandoraden. Det för pullbegäranden, ärenden och andra GitHub-begrepp till terminalen där du redan arbetar med git och din kod.',
  'GitHub CLI finns för arkiv som finns på GitHub.com och GitHub Enterprise Server 2.20+ och kan installeras på macOS, Windows och Linux.',
  'Jämförelse med hub:',
  'Under många år var hub (https://github.com/github/hub) det inofficiella kommandoradsverktyget för GitHub. gh är ett nytt projekt som hjälper oss att utforska hur ett officiellt kommandoradsverktyg för GitHub kan se ut med en grundläggande annorlunda utformning. Båda verktygen för GitHub till terminalen, men hub fungerar som en proxy för git medan gh är ett fristående verktyg. Läs den utförligare förklaringen på https://github.com/cli/cli/blob/trunk/docs/gh-vs-hub.md för att få veta mer.']),
 'python3-coloredlogs': ('Färgad terminalutmatning för Pythons loggningsmodul (Python 3)', [
  'Paketet coloredlogs gör det möjligt att använda färgad terminalutmatning med Pythons loggningsmodul. Klassen ColoredFormatter ärver från logging.Formatter och använder ANSI-escapesekvenser för att visa loggmeddelanden i färg. Den använder bara standardfärger och bör därför fungera i alla UNIX-terminaler.',
  'Detta paket tillhandahåller modulerna för Python 3.']),
 'libspice-client-glib-2.0-8': ('GObject för kommunikation med Spice-servrar (körtidsbibliotek)', [
  'libspice-glib4 tillhandahåller GLib-objekt för avkodning av spice-protokollet och rendering av ytor.',
  'Detta paket tillhandahåller körtidsbiblioteket.']),
 'wine32': ('Implementering av Windows API – laddare för 32-bitars binärfiler', [
  'Wine är en fri implementation av MS-Windows API.',
  'Detta paket tillhandahåller laddaren för binärfiler för 32-bitars Windows-program.']),
 'fonts-vlgothic': ('Japanskt TrueType-typsnitt från Vine Linux', [
  'VL Gothic är ett vackert och fritt japanskt TrueType-typsnitt i Gothic-stil som utvecklats av Project Vine.',
  'Det bygger på Sazanami Gothic (av Electronic Font Open Laboratory) och typsnitten M+1C/M+1M (av M+ FONTS PROJECT).']),
 'libjs-lunr': ('Enkel fulltextsökning för webbläsare', [
  'Lunr.js är ett litet bibliotek för fulltextsökning som används i webbläsaren. Det indexerar JSON-dokument och tillhandahåller ett enkelt sökgränssnitt för att hämta de dokument som bäst matchar textfrågor.',
  'Detta paket tillhandahåller Lunr för direkt användning i webbläsare.',
  'Webbläsare som inte stöder ES5 behöver ett JavaScript-kompatibilitetslager för att Lunr ska fungera. Man kan använda Augment.js, ES5-Shim eller något annat bibliotek som kompletterar äldre webbläsare med en ES5-kompatibel JavaScript-miljö.']),
 'libraw25': ('Bibliotek för avkodning av RAW-bilder', [
  'LibRaw är ett bibliotek för att läsa RAW-filer från digitala stillbildskameror (CRW/CR2, NEF, RAF, DNG och andra).',
  'Detta paket innehåller det delade biblioteket.']),
}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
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
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT OR IGNORE INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?)",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
