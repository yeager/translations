#!/usr/bin/env python3
"""Correct eight source-compared drafts, then run all local QA tools."""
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
EXPECTED_SOURCE = {'libslirp0': '7ea6f55eab0dba3511f0e4cabf4da99d9269dfb500f955589e63ab63b971bde4', 'python3-numpy-dev': '0f73f906c7657cec2c1c0175939d19a9d79a268fc06537a25731d7381ee93643', 'python3-zope.interface': '4e99ce5fc79863b779c4d0c8b317d7ce83b734ffa7949cae73da475a42c42d91', 'libvirt-daemon-driver-qemu': 'ac2703e70ae192cde2bd5581f6d8994b795f51bad0c39bdb4fcab46e26bad167', 'libkf5completion-data': '41792e999ed06b173913d75e5b334bd2dce2f7bd5d10c9f699fae8f7b7f1d7ea', 'libtypes-serialiser-perl': '4c68aa5e53fe2a538d64766441d06c36762f812bde93427b7d0d02a49b5f1ae2', 'libcairomm-1.0-1v5': '439ab23930fc2e2e0ba5a802559b71f99498c9cae153816235bf593f2db7048a', 'libbabl-0.1-0': 'dc75ce29f563f75edc927fde8eee95a25f7a16d95f2033da1dca9e2309efaf52'}  # gitleaks:allow - public source SHA256 digests

TEXT = {
 'libslirp0': ('Allmänt användbart bibliotek för TCP/IP-emulering', [
  'libslirp är ett nätverksbibliotek i användarläge som används av virtuella maskiner, containrar och olika verktyg.',
  'Detta paket innehåller själva biblioteket.']),
 'python3-numpy-dev': ('Python-bibliotek för numeriska beräkningar (headerfiler för Python 3)', [
  'NumPy innehåller ett kraftfullt N-dimensionellt arrayobjekt, avancerade funktioner för broadcasting, verktyg för att integrera C/C++- och Fortrankod samt användbara funktioner för linjär algebra, Fouriertransformer och slumptal.',
  'Detta paket installerar de headerfiler för utveckling som behövs för att bygga C/C++-tillägg med NumPy för Python 3.']),
 'python3-zope.interface': ('Gränssnitt för Python 3', [
  'Detta paket tillhandahåller en implementation av objektgränssnitt för Python. Gränssnitt är en mekanism för att märka objekt som överensstämmande med ett visst API eller kontrakt. Paketet kan därför betraktas som stöd för metodiken Design by Contract i Python.',
  'Detta är Python 3-versionen.']),
 'libvirt-daemon-driver-qemu': ('Virtualiseringsdemon – anslutningsdrivrutin för QEMU', [
  'libvirt tillhandahåller ett långsiktigt stabilt API för kommunikation med olika hypervisorer. Arkitekturen är mycket modulär och de flesta funktionerna är implementerade som valfria drivrutiner. Det kan användas från C och flera andra programmeringsspråk och utgör grunden för virtualiseringslösningar för en rad användningsfall.',
  'Detta paket innehåller QEMU-anslutningsdrivrutinen.']),
 'libkf5completion-data': ('Gränssnittskomponenter med avancerad automatisk komplettering', [
  'KCompletion tillhandahåller gränssnittskomponenter med avancerat stöd för komplettering samt en kompletteringsklass på lägre nivå som kan användas med egna gränssnittskomponenter.',
  'Detta paket innehåller översättningarna.']),
 'libtypes-serialiser-perl': ('Modul med enkla datatyper för vanliga serialiseringsformat', [
  'Types::Serialiser tillhandahåller några extra datatyper som används av vanliga serialiseringsformat som JSON och CBOR. Tanken är att ha ett arkiv med enkla eller små konstanter och behållare som kan delas mellan olika implementationer så att de kan samverka.']),
 'libcairomm-1.0-1v5': ('C++-bindningar för Cairo (delade bibliotek)', [
  'cairomm tillhandahåller C++-bindningar för grafikbiblioteket Cairo, ett plattformsoberoende bibliotek som erbjuder kantutjämnad vektorbaserad rendering för flera renderingssystem.',
  'Detta paket innehåller de delade biblioteken.']),
 'libbabl-0.1-0': ('Dynamiskt bibliotek för konvertering mellan godtyckliga pixelformat', [
  'Babl är ett dynamiskt bibliotek för konvertering mellan godtyckliga pixelformat. Det konverterar mellan de otaliga bufferttyper som bilder kan lagras i. Babl hjälper till med befintliga pixelformat och underlättar även skapandet av nya och ovanliga format.']),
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
