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
EXPECTED_SOURCE = {'librecode3': '45c42de4a01dde605d966c3e245c6d321019eca1c3c887c2024e3719d934af29', 'php-mariadb-mysql-kbs': 'c0478d067141ca91bd7add681c3a823514d0553b672aa20116473f7cca5ce886', 'php-phpmyadmin-shapefile': '10bb2dd443085243ff23e2f27e821b21c8be80bd6e22fe703936749dcd89c7bf', 'php-phpmyadmin-sql-parser': 'f81f54aaae48efa6c470765f9c66bb722bdf0876493fcc7c56466179f77693b5', 'php-google-recaptcha': '8b5b91d0cdf895f24a666cbfb83afd496f1d6865afc87b21edb5b3059445db1d', 'libconfig-simple-perl': '1485eee05e3fc5630a61246a100550edb2b04c6cd4a1ba2172853854a6b372fa', 'libfile-touch-perl': '84c6fe10afcea0424505f9f466f8b6414ac99b16ba12d751f731976c01b935ba', 'python3-pyasyncore': '7a07d8e610aac145e5291c99a7c970a5936d386602df8d0f9d9850622f7a660c'}
TEXT = {'librecode3': ['Delat bibliotek som recode baseras på', ['Detta omkodningsbibliotek konverterar filer mellan olika kodade teckenuppsättningar och ytkodningar. Biblioteket känner igen eller producerar mer än 300 olika teckenuppsättningar och kan konvertera filer mellan nästan alla par av dem. De flesta teckenuppsättningarna i RFC 1345 och alla teckenuppsättningar i libiconv stöds.']], 'php-mariadb-mysql-kbs': ['Kunskapsbas om MariaDB- och MySQL-servervariabler', ['Det här biblioteket kan användas för att komma åt data från MariaDB:s och MySQL:s kunskapsbaser. Du kan begära dokumentationslänken för en servervariabel och biblioteket kommer att returnera den.']], 'php-phpmyadmin-shapefile': ['ESRI ShapeFile-bibliotek för PHP', ['Detta bibliotek analyserar ESRI ShapeFile-filer och stöder redigering av ShapeFiles och tillhörande information (DBF-fil).']], 'php-phpmyadmin-sql-parser': ['Validerande SQL-lexer och parser', ['Detta bibliotek analyserar SQL-satser och kan tokenisera, kontrollera och syntaxmarkera dem. Det kan också ändra den analyserade frågan.', 'Detta bibliotek fokuserar på MySQL-dialekten.']], 'php-google-recaptcha': ['reCAPTCHA PHP-klientbibliotek', ['reCAPTCHA är en kostnadsfri CAPTCHA-tjänst som skyddar webbplatser från skräppost och missbruk. Detta är kod skriven av Google som tillhandahåller insticksmoduler för tredjepartsintegration med reCAPTCHA.']], 'libconfig-simple-perl': ['Enkel konfigurationsfilklass', ['Att läsa och skriva konfigurationsfiler är en av de vanligaste uppgifterna vid programvarudesign. Config::Simple är biblioteket som hjälper dig med detta.', 'Config::Simple är en klass som representerar ett konfigurationsfilobjekt. Den stöder flera konfigurationsfilsyntaxer och försöker identifiera filens syntax för att analysera den på rätt sätt. Biblioteket stöder analys, uppdatering och skapande av konfigurationsfiler.']], 'libfile-touch-perl': ['Perl-gränssnitt till funktioner som liknar touch', ['File::Touch låter dig uppdatera tidsstämplar för åtkomst och ändring och skapa filer som saknas vid behov. Du kan också ändra enbart den ena tidsstämpeln, välja att inte skapa filer som saknas och använda tidsstämplar från en annan fil.']], 'python3-pyasyncore': ['asyncore för Python 3.12 och senare', ['Detta paket innehåller modulen asyncore som finns i Python-versioner före 3.12. Den tillhandahålls så att befintlig kod som är beroende av ”import asyncore” kan fortsätta att användas utan betydande omarbetning.', 'Modulens källkod är hämtad direkt från Pythons standardbibliotek. Den specifika versionen av asyncore.py som används är den senaste uppdateringen före tillägget av borttagningsvarningar vid import och är i princip identisk med den version som medföljer Python 3.9.', 'Observera att nya projekt bör föredra asyncio.']]}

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
