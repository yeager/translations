#!/usr/bin/env python3
"""Correct seven source-compared drafts, then run all local QA tools."""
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
EXPECTED_SOURCE = {'thunar-media-tags-plugin': '5c0411ca4056fa226e81c70176c51ce6f154eacda75fa5dea47c0b39e513d4ed', 'libtumbler-1-0t64': 'edab453a203661700871d58549c6338bf684b64d74b58023dea100142e7e0e3f', 'libzmq5': '4640aac735adbbfc6321fa7bcc3ed020f0d601e692e079876d68ab04bec56222', 'redis-tools': 'd5b304988eb1282b48252a7d0d6707e54df08ad94c397e43ced610ce4782b357', 'locate': '0f56c8c317807ecc3d116c2caba7d54b1c128ae9fc6f67fd71698710f50b138e', 'libchromaprint1': 'c6294c7116adf842e6e02749ff77273a6750500c8c7b66cb3481b55c813036cc', 'libxml-sax-base-perl': '7059ab1a9700f0ed8f694e6dc158e28130b98208f59ece73ed2d1d733bec1438'}  # gitleaks:allow - public source SHA256 digests

TEXT = {
 'thunar-media-tags-plugin': ('Insticksmodul för medietaggar i filhanteraren Thunar', [
  'Denna insticksmodul gör det möjligt att redigera taggar från filhanteraren Thunar och att byta namn på filer utifrån taggar i Thunar Bulk Renamer.']),
 'libtumbler-1-0t64': ('Bibliotek för Tumbler, en D-Bus-tjänst för miniatyrbilder', [
  'Tumbler är en D-Bus-tjänst som program kan använda för att begära miniatyrbilder för olika URI-scheman och MIME-typer. Den implementerar D-Bus-specifikationen för hantering av miniatyrbilder som beskrivs på http://live.gnome.org/ThumbnailerSpec.',
  'Detta paket innehåller det delade biblioteket.']),
 'libzmq5': ('Lättviktig kärna för meddelandehantering (delat bibliotek)', [
  'ØMQ är ett bibliotek som utökar standardgränssnitten för socklar med funktioner som traditionellt tillhandahålls av specialiserade mellanprogram för meddelandehantering.',
  'ØMQ-socklar ger en abstraktion för asynkrona meddelandeköer, flera meddelandemönster, meddelandefiltrering (prenumerationer), sömlös åtkomst till flera transportprotokoll med mera.',
  'Detta paket innehåller det delade biblioteket libzmq.']),
 'redis-tools': ('Beständig nyckelvärdesdatabas med nätverksgränssnitt (klient)', [
  'Redis är en nyckelvärdesdatabas som liknar memcache, men lagrade data är beständiga. Redis har dessutom inbyggt stöd för att ändra och söka i datastrukturer som listor och mängder atomärt.',
  'Detta paket innehåller kommandoradsklienten och andra verktyg.']),
 'locate': ('Underhåll och sökning i ett index över en katalogstruktur', [
  'updatedb skapar ett index över filer och kataloger. GNU locate kan användas för att snabbt söka i detta index.']),
 'libchromaprint1': ('Bibliotek för ljudfingeravtryck', [
  'Chromaprint är ett bibliotek för att beräkna ljudfingeravtryck som används av tjänsten Acoustid. Dess främsta syfte är att ge en exakt identifierare för spår på skivor.',
  'Detta paket innehåller det delade biblioteket.']),
 'libxml-sax-base-perl': ('Basklass för SAX-drivrutiner och filter', [
  'XML::SAX::Base är en basklass för PerlSAX-drivrutiner och filter. De främsta fördelarna är enkel vidarebefordran av händelser till rätt hanterare (den kontrollerar att hanteraren har implementerat metoden eller definierat en AUTOLOAD) och garantin att filter vidarebefordrar händelser som de inte implementerar till efterföljande hanterare som kan vara intresserade av dem.',
  'Detta paket tillhandahåller även XML::SAX::Exception.']),
}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','assistant_compared') ORDER BY rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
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
