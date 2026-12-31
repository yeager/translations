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
EXPECTED_SOURCE = {'xdg-terminal-exec': 'c4b5e14d1fb34545a837b71449ff632b80fb8e8bd5deb6f699c67a7d04258369', 'php-psr-cache': '255d2e4f3b8c5d55ffd0375b237dc3bb1966243a97bd8647a39fc86451a2028b', 'python3-wrapt': 'cce6c99ca5dce99bae26d345e31a1262256385bb1821b350b79a7b9cdc501564', 'xfonts-scalable': '15761ca625237d46816e0763de8c68f01d4c950a596dec289fdc41e2db24047e', 'fonts-hosny-amiri': '7f1f441cc4a75e7e4111388689a6fbaeab2c469875895fa6ffb2cae2ed8ea965', 'ssmtp': '4576134b466c4e9376ba1473ae76b51c3541bc55ce5e76983d8159e7003c0260', 'libclang1-21': '898addc6f2358692675570f5471488f21a32574eb2ee5c35e4b70a03247daeb0', 'fonts-tlwg-typo-otf': '60e668a3db3142019ae9dc57a197b21f51972a2883ab98f44e9f5104bd3044a2'}
TEXT = {'xdg-terminal-exec': ['Verktyg för att starta användarens standardterminal', ['xdg-terminal-exec är en implementering av en föreslagen freedesktop.org-specifikation för att starta användarens standardprogram för terminaler.']], 'php-psr-cache': ['Gemensamt gränssnitt för cachebibliotek', ['Detta innehåller alla gränssnitt som definieras av PSR-6.', 'Observera att detta inte är en egen cache-implementering. Det är endast ett gränssnitt som beskriver en cache-implementering. Se specifikationen för mer information.']], 'python3-wrapt': ['Dekoratorer, omslag och dynamisk ändring av Python-objekt', ['Syftet med wrapt-modulen är att tillhandahålla en transparent objektproxy för Python som kan användas som grund för att konstruera funktionsomslag och dekoratorfunktioner.', 'Wrapt-modulen lägger stor vikt vid korrekthet. Den går därför långt utöver befintliga mekanismer som functools.wraps() för att säkerställa att dekoratorer bevarar möjligheten till introspektion, signaturer, typkontroll och så vidare. Dekoratorerna som kan konstrueras med hjälp av modulen fungerar i betydligt fler situationer än vanliga dekoratorer och ger ett mer förutsägbart och konsekvent beteende.', 'För att hålla omkostnaden så låg som möjligt används en C-tilläggsmodul för prestandakritiska komponenter. En automatisk övergång till en ren Python-implementering finns också för målsystem som saknar en kompilator för att kompilera C-tillägget.']], 'xfonts-scalable': ['Skalbara teckensnitt för X', ['xfonts-scalable tillhandahåller teckensnitt som kan ritas i valfri storlek av X-servern eller teckensnittsservern utan kvalitetsförlust. I de flesta fall bör X-teckensnittsservern (xfs) och/eller en X-server vara installerad för att göra teckensnitten tillgängliga för X-klienter.', 'Detta paket saknar tre teckensnitt från X.Org-källarkiven eftersom licensvillkoren för teckensnitten inte uppfyller Debians riktlinjer för fri programvara. Det rör sig om Type1-teckensnitten Adobe Utopia, IBM Courier och Bigelow & Holmes (B&H) Luxi.', 'Detta paket kräver paketet xutils för att förbereda teckensnittskatalogerna för användning av en X-server eller X-teckensnittsserver.']], 'fonts-hosny-amiri': ['Arabiskt teckensnitt i Naskh-stil för typografi', ['Amiri är ett klassiskt arabiskt typsnitt i Naskh-stil för sättning av böcker och annan löpande text.', 'Utformningen återupplivar det vackra typsnitt som Bulaq Press i Kairo, även känt som Amiria Press, introducerade i början av 1900-talet och som teckensnittet har fått sitt namn efter.', 'Amiri täcker hela Unicode 6.0-blocken Arabic och Arabic Supplement samt kompatibilitetsblocken Arabic Presentation Forms-A och B.']], 'ssmtp': ['Mycket enkel MTA för att skicka e-post från systemet till en e-posthubb', ['Ett säkert, effektivt och enkelt sätt att överföra e-post från ett system till din e-posthubb. Det innehåller inga suid-binärer eller andra farliga saker, ingen e-postspool att rota i och inga demoner som körs i bakgrunden. E-posten vidarebefordras helt enkelt till den konfigurerade e-postvärden. Konfigurationen är mycket enkel.', 'VARNING. Detta är allt programmet gör. Det tar inte emot e-post, expanderar inte alias och hanterar inga köer. Sådant hör hemma på en e-posthubb med en systemadministratör.']], 'libclang1-21': ['C-gränssnitt till Clang-biblioteket', ['Clang-projektet tillhandahåller ett gränssnitt för C, C++, Objective C och Objective C++ som bygger på LLVM-kompilatorn. Målet är att erbjuda en ersättare för GNU Compiler Collection (GCC).', 'Clang implementerar alla ISO C++-standarder för 1998, 2011, 2014 och 2017 och ger även stöd för större delen av C++20.', 'Detta paket innehåller Clang-biblioteket.', 'C-gränssnittet till Clang tillhandahåller ett relativt litet API med funktioner för att analysera källkod till ett abstrakt syntaxträd (AST), läsa in redan analyserade syntaxträd, gå igenom träden, koppla fysiska källkodspositioner till element i träden och annat som stöder Clang-baserade utvecklingsverktyg.']], 'fonts-tlwg-typo-otf': ['Thailändskt OpenType-teckensnitt TlwgTypo', ['Det här paketet tillhandahåller det thailändska teckensnittet TlwgTypo med fast teckenbredd från TLWG i OpenType-format.', 'Teckensnittet är helt fastbreddat för thailändska. Alla glyfer har samma bredd, även kombinerande tecken, men vissa regler i teckensnittet kombinerar dem med grundtecken.', 'Glyfernas former är utformade för att likna thailändska elektriska skrivmaskiners.']]}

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
