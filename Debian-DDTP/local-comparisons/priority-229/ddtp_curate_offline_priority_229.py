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
EXPECTED_SOURCE = {'meld': '2c2e8a366c17ca98ea83ddb181711eb17fd92a882e2e196e509c8d0da71343a3', 'gnome-shell-extension-manager': '2ef6f4ca9f154002279534cf495158c9d41a449838b55cfec60ce73b8090f6f5', 'libsz2': '62f09dfd8103d21b321eaf6429b84cfd7bdb59d06c955f88f05dd7d3be7efac0', 'python3-legacy-cgi': '9f7ff23037966b67c3ff998962ce57c0b1556efd5287b90cdf6b4f3c294dc55c', 'rasdaemon': '66fa73d3e5523fd2dc1b81d84f9f3f1538f1d850551e298a40fba322be59e47f', 'mercurial-common': 'c7612d145e23ccf81be9c484c2f9ac7fc0503eb80a9a4d30fb1f6237cf585926', 'libappconfig-perl': 'ead80af19e5888365edb8d8c93c6171b54fe25ba5081c5b1c26330539f55ddb5', 'librsync2t64': 'cabb1b47ad1300c5d995549f5227076adc57d00a6f636084ea0a412a63d5b7b8'}
TEXT = {'meld': ['Grafiskt verktyg för att jämföra och slå samman filer', ['Meld är ett grafiskt program för att visa skillnader och slå samman filer på GNOME-skrivbordet. Det stöder jämförelser av två eller tre filer, rekursiva katalogjämförelser, jämförelser av kataloger under versionskontroll (Bazaar, Codeville, CVS, Darcs, Fossil SCM, Git, Mercurial, Monotone, Subversion) samt manuell och automatisk sammanfogning av filskillnader.']], 'gnome-shell-extension-manager': ['Verktyg för hantering av GNOME Shell-tillägg', ['GNOME Shell Extension Manager är ett verktyg som hjälper dig att hantera dina installerade GNOME Shell-tillägg.']], 'libsz2': ['Bibliotek för adaptiv entropikodning – SZIP', ['Libaec erbjuder snabb förlustfri komprimering av signerade eller osignerade heltal med en bredd på 1 till 32 bitar (sampel). Libaec implementerar Golomb Rice-kodning enligt dokumenten 121.0-B-2 [1] och 120.0-G-2[2] i Space Data System Standard.', 'Det här paketet erbjuder en fri ersättning som kan användas direkt i stället för komprimeringsbiblioteket SZIP.']], 'python3-legacy-cgi': ['Förgrening av standardbibliotekets cgi- och cgitb-moduler', ['Detta paket innehåller en förgrening av standardbiblioteksmodulerna cgi och cgitb. De har planerats för borttagning och togs bort från Pythons standardbibliotek i Python 3.13 enligt PEP 594.']], 'rasdaemon': ['Verktyg för att ta emot RAS-felspårningar', ['rasdaemon är ett RAS-loggningsverktyg (Reliability, Availability and Serviceability). Det registrerar för närvarande minnesfel med hjälp av EDAC-spårningshändelser. EDAC är drivrutiner i Linux-kärnan som hanterar detektering av ECC-fel från minneskontroller för de flesta kretsuppsättningar på x86- och ARM-arkitekturer. Denna komponent i användarutrymmet består av ett init-skript som ser till att EDAC-drivrutiner och DIMM-etiketter laddas vid systemstart samt ett verktyg för att rapportera aktuella felantal från EDAC:s sysfs-filer.']], 'mercurial-common': ['Lättanvänt, skalbart distribuerat versionshanteringssystem (gemensamma filer)', ['Mercurial är ett snabbt och lättviktigt system för källkodshantering som är utformat för effektiv hantering av mycket stora distribuerade projekt.', 'Detta paket innehåller de arkitekturoberoende komponenterna i Mercurial och är i allmänhet oanvändbart utan paketet mercurial.']], 'libappconfig-perl': ['Perl-moduler för hantering av konfigurationsfiler och kommandorader', ['AppConfig är en samling Perl 5-moduler för att läsa konfigurationsfiler och analysera kommandoradsargument. Observera att skrivning av konfigurationsfiler inte stöds för närvarande.', 'AppConfig stöder en flexibel syntax för konfigurationsfiler med stöd för flaggor (booleska värden) samt värden med ett eller flera element (listor eller hashtabeller). För varje alternativ kan en standardrutin och en valideringsrutin eller ett reguljärt uttryck anges.', 'Miljövariabler, filvariabler och tilde (~) stöds och kan användas för valda konfigurationsalternativ. För långa textblock kan du också använda Perls HEREDOC-syntax. Dessutom finns en mekanism för att använda alla dessa funktioner via CGI.']], 'librsync2t64': ['Bibliotek för rsync:s fjärrdeltaalgoritm', ['librsync implementerar rsync:s fjärrdeltaalgoritm, som möjliggör effektiva fjärruppdateringar av en fil utan att både den gamla och den nya versionen behöver finnas hos sändaren. Biblioteket har en strömbaserad utformning så att det enkelt kan integreras i nätverksapplikationer.', 'librsync används av säkerhetskopieringsprogrammen rdiff-backup och duplicity.']]}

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
