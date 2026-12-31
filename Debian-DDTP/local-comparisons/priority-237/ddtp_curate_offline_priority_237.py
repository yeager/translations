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
EXPECTED_SOURCE = {'liblchown-perl': '007d7391c0f1f50cbc735feb1df7b93a7073c3db47c200432c3d109f2472fc3e', 'rsnapshot': '92fd93533bfe538dc22c8074905910be98eb9b70d8b39214a2a37488ca78a93b', 'libsss-sudo': '03c3fa0f11652cb509dbd733947eb9e444d003164ba0b145b91429846492a01c', 'javascript-common': 'cfcec1e1b894fb921e3371e996bf383ffb5ba715415d75539c6850d0bd2831f8', 'pxlib1': 'e31de0344c98bea49aff3f86b0a67cb1532e06e063df057710874110d9225d46', 'python3-musicbrainzngs': 'd998a63ee374e0def7c0c0e1368821944fae71aeaedc42370a2cb20288341f08'}
TEXT = {'liblchown-perl': ['Perl-gränssnitt till systemanropet lchown()', ['Lchown tillhandahåller ett Perl-gränssnitt till UNIX-systemanropet lchown(2). Anropet lchown(2) är användbart för att ändra ägare och grupp för symboliska länkar i stället för att ändra dessa uppgifter för länkarnas verkliga mål.']], 'rsnapshot': ['Verktyg för lokala och fjärranslutna ögonblicksbilder av filsystem', ['rsnapshot är ett rsync-baserat verktyg för att ta ögonblicksbilder av filsystem. Det kan göra inkrementella säkerhetskopior av lokala och fjärranslutna filsystem för valfritt antal maskiner. rsnapshot använder hårda länkar i stor utsträckning, så diskutrymme används bara när det är absolut nödvändigt.']], 'libsss-sudo': ['Kommunikationsbibliotek för sudo', ['Detta verktygsbibliotek möjliggör kommunikation mellan sudo och SSSD för att SSSD ska kunna cachelagra sudo-regler.']], 'javascript-common': ['Grundläggande stöd för JavaScript-bibliotekspaket', ['Webbapplikationer som använder JavaScript behöver distribuera det via HTTP. En gemensam sökväg för alla skript gör att man slipper aktivera sökvägen i HTTP-servern för varje paket.', 'Detta är ett hjälppaket som skapar /usr/share/javascript och aktiverar den i webbservrarna Apache och Lighttpd.']], 'pxlib1': ['Bibliotek för läsning och skrivning av Paradox-databasfiler', ['Biblioteket kan läsa och skriva Paradox-databasfiler. Alla versioner av Paradox stöds. Stora binära objekt kan endast läsas. Primära indexfiler kan läsas och skrivas.']], 'python3-musicbrainzngs': ['Python 3-bindningar för MusicBrainz NGS-webbtjänstgränssnittet', ['Detta paket tillhandahåller ett Python 3-gränssnitt till MusicBrainz NGS-API.', 'MusicBrainz är ett öppet musikuppslagsverk som samlar in musikmetadata och gör dem tillgängliga för allmänheten.']]}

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
