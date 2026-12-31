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
EXPECTED_SOURCE = {'libjs-jquery-metadata': '319e4faf41deb8dcf3bc352e7e0fd498f6533ffed1552d1873e82c2305a1607a', 'munin': '2a4fd848ab3f7bdc8009f19d3eb17272e20b77bbc21b26588add4c7c9c2daad9', 'liblist-someutils-xs-perl': '5527074ecec18b8ac68d7d61185e4d1b2400c893d396ee2307faa474c4725eb9'}
TEXT = {'libjs-jquery-metadata': ['jQuery-plugin för att analysera metadata från element', ['Ställer in vilken typ av metadata som ska användas. Metadata kodas i JSON, och varje egenskap i JSON blir en egenskap hos själva elementet.', 'Det finns tre typer av metadataglagring som stöds:', 'attr: Inuti ett attribut. Parametern name anger *vilket* attribut.', 'class: Inuti class-attributet, omslutet av klamrar: { }', 'elem: Inuti ett underordnat element (t.ex. en skripttagg). Parametern name anger *vilket* element.', 'Metadata för ett element laddas första gången elementet öppnas via jQuery.', 'Du kan därför definiera metadatatypen, använda $(expr) för att ladda metadatan till de element som matchar expr, sedan omdefiniera metadatatypen och köra ytterligare ett $(expr) för andra element.']], 'munin': ['Nätverksövergripande graframar (grafiker/samlare)', ['Munin är en mycket flexibel och kraftfull lösning för att skapa grafer över nästan allt i nätverket. Det är samtidigt mycket enkelt att installera och konfigurera.', 'Det här paketet innehåller grafritaren och datainsamlaren. Du behöver bara en instans av den i ditt nätverk. Den hämtar regelbundet data från alla noder i nätverket som den känner till och använder dem sedan för att skapa grafer och HTML-sidor som du kan visa i valfri grafisk webbläsare.', 'Den kan också varna dig om något värde ligger utanför en förinställd gräns, vilket är användbart om du till exempel vill bli varnad när ett filsystem håller på att bli fullt. Du kan låta Munin köra ett valfritt kommando när en varning behövs eller använda det inbyggda stödet för Nagios.', 'Munin är skrivet i Perl och använder i stor utsträckning Tobi Oetikers utmärkta RRDtool. För ett verkligt exempel på Munin i bruk kan du följa en länk från <http://munin-monitoring.org/> till en driftsatt installation.']], 'liblist-someutils-xs-perl': ['modul som tillhandahåller XS-implementering för List::SomeUtils', ['List::SomeUtils::XS tillhandahåller en snabb, kompilerad XS-implementering av nyckelfunktioner som finns i List::SomeUtils.', 'Det finns inga direkt användarvända delar här. Installera paketet liblist-someutils-perl för modulen som användare anropar och för information om dess API.']]}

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
    db.execute("INSERT OR IGNORE INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?)",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
