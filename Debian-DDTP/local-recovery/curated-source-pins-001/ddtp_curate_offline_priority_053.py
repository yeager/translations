#!/usr/bin/env python3
"""Correct twelve source-compared drafts, then run all local QA tools."""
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
EXPECTED_SOURCE = {'libsratom-0-0': 'f44a79589f2d97fae7d09529b7051e2da34e9f5ccdf3953dcc64168ac9846ecb', 'libkimageannotator-common': '5412cac31170b4f6bbc08b57a71a6e9ccb21c40db8e4bb4eb87c31d81b8b860a', 'atril-common': '8ebb88654d01bc301d297435cef75fa1646e01bf15e0cfc5a397b266d953b44d', 'libkimageannotator-qt6-0': 'd1353a2d1ee520d14f169bd8b60a693f3605c840e318d03e114f61b95571bbd3', 'fonts-liberation2': '8d9dcc174f2fa247112ab7ccce4c7a976d255024915c17e1f88f4f111140f324', 'default-jre-headless': '5a32aa6c13e7bd4d494571aa40bd8939e04b7669295afea471206f0ca380dda8', 'kate-data': '9ef94b171148a6c03f83c4b007154b10944341ed6a1e04aeeafcb94ebecbc41f', 'python3-pil.imagetk': '05854eb2128496a5a3c8fe28ad1e7bc16acb63e24d1543292448492bdd27a0af', 'python3-webencodings': '72c106501d8aa6a58d30b2ad0b25139f05569b98b478e67d23148e254a8aff46', 'libdjvulibre-text': '7b428841472432367c77304880542be78974bd04d1992fde1100c9394cf881ac', 'libakonadisearch-bin': '068146b553c8e6398f8809ee00c0ce4784dabe6b3f130e5803eb2fa469c31be9', 'libaugeas0': '3e3fc84fa0f7374b26690d2578455c792ee535275febc5c18ba637acfabd65c3'}  # gitleaks:allow - public source SHA256 digests

TEXT = {
 'libsratom-0-0': ('Bibliotek för serialisering av LV2-atomer till och från Turtle', [
  'Sratom är ett nytt C-bibliotek för att serialisera LV2-atomer till och från Turtle. Det är avsett att vara en fullständig lösning för serialisering av LV2-atomer, så att implementationer kan serialisera binära atomer till strängar och läsa tillbaka dem. Detta är särskilt användbart för att spara tillståndet hos insticksmoduler eller för att styra dem över nätverket på ett transparent sätt. Sratom använder Serd och Sord för arbetet. Det är ett litet bibliotek som är implementerat i en enda källfil och kan inkluderas direkt i projekt om man vill undvika ett beroende.']),
 'libkimageannotator-common': ('Bibliotek för bildannotering (gemensamma datafiler)', [
  'Biblioteket kImageAnnotator tillhandahåller verktyg för att annotera bilder. Det används av projektet ksnip.',
  'Detta paket tillhandahåller de arkitekturoberoende filer som biblioteket använder, inklusive översättningsfilerna.']),
 'atril-common': ('Dokumentvisaren Atril för MATE (gemensamma filer)', [
  'Atril är en enkel dokumentvisare för flersidiga dokument. Den kan visa och skriva ut filer i formaten PostScript (PS), Encapsulated PostScript (EPS), DJVU, DVI, EPUB, ComicBook och Portable Document Format (PDF).',
  'Detta paket innehåller de arkitekturoberoende filerna.']),
 'libkimageannotator-qt6-0': ('Bibliotek för bildannotering (Qt 6-bibliotek)', [
  'Biblioteket kImageAnnotator tillhandahåller verktyg för att annotera bilder. Det används av projektet ksnip.',
  'Detta paket tillhandahåller det delade Qt 6-biblioteket.']),
 'fonts-liberation2': ('Övergångspaket', [
  'Detta är ett platshållarpaket. Det kan tas bort utan risk.']),
 'default-jre-headless': ('Standardkörmiljö för Java eller kompatibla program (utan grafik)', [
  'Detta beroendepaket pekar på den körmiljö för Java eller Java-kompatibla program som rekommenderas för denna arkitektur, vilket är openjdk-25-jre-headless för riscv64.',
  'Paketet används som beroende för paket som inte behöver en grafisk skärm vid körning.']),
 'kate-data': ('Delade datafiler för textredigeraren Kate', [
  'Detta paket innehåller de arkitekturoberoende delade datafiler som behövs för redigeraren Kate.']),
 'python3-pil.imagetk': ('Python Imaging Library – ImageTk-modul (Python 3)', [
  'En python-pil-modul som är beroende av Tk.']),
 'python3-webencodings': ('Python-implementering av WHATWG:s kodningsstandard', [
  'För att vara kompatibla med äldre webbinnehåll vid tolkning av något som Content-Type: text/html; charset=latin1 måste verktygen använda en särskild uppsättning alias för kodningsetiketter samt vissa regler som har företräde. Till exempel är US-ASCII och iso-8859-1 på webben egentligen alias för windows-1252, och en UTF-8- eller UTF-16-BOM har företräde framför alla andra kodningsdeklarationer. Kodningsstandarden definierar alla sådana detaljer så att implementationer inte behöver rekonstruera varandras funktion genom att analysera dem.',
  'Denna modul innehåller kodningsetiketter och identifiering av BOM, men själva implementationen av kodare och avkodare kommer från Python.',
  'Detta paket innehåller modulen för Python 3.']),
 'libdjvulibre-text': ('Filer för språkstöd till libdjvulibre', [
  'Filer för språkstöd som libdjvulibre använder vid körning.']),
 'libakonadisearch-bin': ('Akonadi-sökbibliotek – körbara filer för körning', [
  'Bibliotek som används för att söka i Akonadis PIM-dataserver.',
  'Detta paket innehåller körbara filer som behövs vid körning.']),
 'libaugeas0': ('Augeas-bibliotek och API för redigering av konfiguration', [
  'Augeas är ett verktyg för att redigera konfiguration. Det tolkar konfigurationsfiler i deras ursprungliga format och omvandlar dem till ett träd. Konfigurationen ändras genom att trädet manipuleras och sparas tillbaka i konfigurationsfiler i ursprungsformatet.',
  'Omvandlingen försöker så långt som möjligt bevara kommentarer och formateringsdetaljer. Den styrs av definitioner av så kallade linser som beskriver filformatet och omvandlingen till ett träd.']),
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
