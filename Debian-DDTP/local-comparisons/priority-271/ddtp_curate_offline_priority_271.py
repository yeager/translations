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
EXPECTED_SOURCE = {'libmate-panel-applet-4-1': '5a42b9e9130da1944f64052da97468b92d6e2014fa4e978e785b1bc044577237', 'geoip-bin': '7fbce5f33b7c9a864af5271e7dd677e2fa9b7a73470c03c4200b7b789610e33c', 'libcompress-raw-zlib-perl': 'abaf9e77113db2529876c4fa3b271dc643605e89d4c09600699227d736e0eda7', 'python3-unidiff': 'ddd9a43d6ecc740890f846872ea3992f37549758d01a341b54fd344ae0f5ac40', 'fonts-adf-berenis': 'b0c7471d367b79de10508f60e4714ba29ac113b0e3692b8f19bc127e7da8ed69', 'libatinject-jsr330-api-java': 'e0e3ee09ee98ac6b6ee7fd07bdaec3580d80d717b40f489619033db6b519ab8c', 'libxml-writer-perl': 'bb7ffdb09557815c6760a350c784ef0632ef88c183278e88ac033a067ce62dac', 'php-net-socket': 'd6e74b6f5c84ba2dab24d8184b59c5c5019ca8c0faf788a23747def754886f91'}  # gitleaks:allow (public source SHA-256 hashes)
TEXT = {'libmate-panel-applet-4-1': ['Bibliotek för MATE Panel-panelprogram', ['MATE Panel är en viktig del av MATE Desktop och tillhandahåller verktygsfältsliknande ”paneler” som kan fästas vid skrivbordets kanter. De används för att starta program och bädda in en rad andra funktioner, såsom snabbstartsikoner, klockan, aviseringsområdet, volymkontroller och batteriladdningsindikatorn samt verktyg för allt från väderprognoser till systemövervakning.', 'Detta paket innehåller biblioteket för MATE Panel-panelprogram.']], 'geoip-bin': ['Kommandoradsverktyg för IP-uppslagning med GeoIP-biblioteket', ['GeoIP är ett C-bibliotek som gör det möjligt att hitta vilket land en IP-adress eller ett värdnamn kommer från. Det använder en filbaserad databas.', 'Databasen innehåller helt enkelt IP-block som nycklar och länder som värden och bör vara fullständigare och mer korrekt än uppslagning med omvänd DNS.', 'Detta paket innehåller kommandoradsverktygen för att slå upp IP-nummer med GeoIP-biblioteket.']], 'libcompress-raw-zlib-perl': ['Lågnivågränssnitt till komprimeringsbiblioteket zlib', ['Compress::Raw::Zlib är en Perl-modul som tillhandahåller ett lågnivågränssnitt till komprimeringsbiblioteket zlib. Den tillhandahåller de grundläggande funktionerna för komprimering och dekomprimering som andra moduler på högre nivå kan använda. Andra moduler ger stöd för komprimering av filer och strömmar.']], 'python3-unidiff': ['Python-bibliotek för tolkning av unified diff (Python 3)', ['Enkelt Python-bibliotek för att tolka och arbeta med data i unified diff-format.', 'Pythons standardbibliotek har modulen difflib som skapar diffar men inte kan läsa eller tillämpa befintliga patchfiler. Det kan denna modul göra.', 'Detta paket installerar biblioteket för Python 3.']], 'fonts-adf-berenis': ['Typsnittet Berenis från Arkandis Digital Foundry', ['Detta är typsnittet Berenis från Arkandis Digital Foundry. Berenis är en samling didone-typsnitt (i stil med Bodoni och Didot).']], 'libatinject-jsr330-api-java': ['Java-API för beroendeinjektion enligt JSR-330', ['AtInject är Java-API:t som tagits fram av expertgruppen för JSR-330: <http://jcp.org/en/jsr/detail?id=330>.', 'Det är en uppsättning API:er som syftar till att standardisera ett utökningsbart paradigm för beroendeinjektion, liknande dem som tillhandahålls av projekten Guice, Spring eller Plexus.']], 'libxml-writer-perl': ['Perl-modul för att skriva XML-dokument', ['XML::Writer är en hjälpmodul för Perl-program som skriver ett XML-dokument. Modulen hanterar all escapning av attributvärden och teckendata och konstruerar olika typer av markup, såsom taggar, kommentarer och bearbetningsinstruktioner.', 'Som standard utför modulen flera kontroller av att utdata är välformade för att hitta fel. Detta kan vara mycket användbart vid utveckling och felsökning, men kan stängas av för produktionskod.', 'Modulen kan köras antingen i normalt läge eller i namnrymdsläge. I namnrymdsläget genererar modulen själv namnrymdsdeklarationerna och utför ytterligare kontroller av utdata.', 'Det finns också stöd för ett förenklat dataläge utan blandat innehåll. Radbrytningar infogas automatiskt runt element och elementen kan valfritt dras in efter sitt nästlingsdjup.']], 'php-net-socket': ['Gränssnitt för nätverksuttag', ['Net_Socket är ett klassgränssnitt till TCP-uttag. Det tillhandahåller blockerande och icke-blockerande lägen med olika läs- och skrivlägen, en byte i taget, blockvis, radvis och i specialformat som IP-adresser i nätverksbyteordning.']]}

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
