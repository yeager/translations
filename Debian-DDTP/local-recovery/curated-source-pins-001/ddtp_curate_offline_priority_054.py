#!/usr/bin/env python3
"""Correct ten source-compared drafts, then run all local QA tools."""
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
EXPECTED_SOURCE = {'libvirt-daemon-driver-secret': '1e95bcd274e34bb193cc72d92248cd4adb523825db4a60a6eb5abdbd72e493e5', 'libvirt-daemon-driver-network': 'd7fa7b572214a3304b930d89bd319686b67fbf35e32a3e11833c454482007031', 'lynx-common': '6a58bf99088de901ea8ed97f3bca7bf167fb8ffa9ed5df189cc47f0e3e6df438', 'libvirt-daemon-driver-storage': 'b683a1d1f138be24955586b228177b31d3469b7c9a4c35a4cac58a013557c3df', 'okular-data': 'ca2df54d47b5bef721575c88ec03ce03cc3518f858b80c6e680ccf2ec532cada', 'libndctl6': '5f1350715f24eab2d1a14a4ee7c79312677122c1d6049146e67267a724e5bba3', 'ark': 'd6a074f8717148af50c0a294abd2e9f4d9374b17d7bd2d617edad927d8fa501d', 'libgtkmm-3.0-1t64': 'f4f7e67e6bcc4b90dae0e63d882acca390c56169999c9571fa0f9118bcd5b86a', 'fonts-lato': '30a4757a206d193d6923a9c4736b6f5cebbbddbd5d3036d11de84105a42dff5b', 'liblwp-mediatypes-perl': '32e1d9f5ea3dc05a500e60d243ff90a3fcd839ff61a849e02c8ec988dde69d07'}  # gitleaks:allow - public source SHA256 digests

TEXT = {
 'libvirt-daemon-driver-secret': ('Virtualiseringsdemon – drivrutin för hemligheter', [
  'libvirt tillhandahåller ett långsiktigt stabilt API för kommunikation med olika hypervisorer. Arkitekturen är mycket modulär och de flesta funktionerna är implementerade som valfria drivrutiner. Det kan användas från C och flera andra programmeringsspråk och utgör grunden för virtualiseringslösningar för en rad användningsfall.',
  'Detta paket innehåller drivrutinen för hemligheter.']),
 'libvirt-daemon-driver-network': ('Virtualiseringsdemon – nätverksdrivrutin', [
  'libvirt tillhandahåller ett långsiktigt stabilt API för kommunikation med olika hypervisorer. Arkitekturen är mycket modulär och de flesta funktionerna är implementerade som valfria drivrutiner. Det kan användas från C och flera andra programmeringsspråk och utgör grunden för virtualiseringslösningar för en rad användningsfall.',
  'Detta paket innehåller nätverksdrivrutinen.']),
 'lynx-common': ('Gemensamma filer för paketet lynx', [
  'Lynx har utvecklats kontinuerligt sedan 1992 och sätter standarden för webbklienter i textläge.',
  'Detta paket innehåller arkitekturoberoende filer som delas av paketet lynx på alla arkitekturer som finns tillgängliga i Debian. Exempel på sådana filer är manualsidor, definitioner av lokaler och MIME-typer samt konfigurationsfiler.']),
 'libvirt-daemon-driver-storage': ('Virtualiseringsdemon – lagringsdrivrutin', [
  'libvirt tillhandahåller ett långsiktigt stabilt API för kommunikation med olika hypervisorer. Arkitekturen är mycket modulär och de flesta funktionerna är implementerade som valfria drivrutiner. Det kan användas från C och flera andra programmeringsspråk och utgör grunden för virtualiseringslösningar för en rad användningsfall.',
  'Detta paket innehåller lagringsdrivrutinen, som tillhandahåller de grundläggande funktioner som behövs för att komma åt diskavbildningar på ett lokalt filsystem.']),
 'okular-data': ('Allmän dokumentvisare – datafiler', [
  'Okular är en allmän dokumentvisare med stöd för avancerade dokumentfunktioner som kommentarer, formulär och inbäddade filer.',
  'Detta paket innehåller arkitekturoberoende datafiler.']),
 'libndctl6': ('Verktygsbibliotek för hantering av libnvdimm-delsystemet', [
  'Delsystemet nvdimm definierar en kärnenhetsmodell och ett gränssnitt för styrmeddelanden för plattformens NVDIMM-resurser, exempelvis dem som definieras av ACPI 6+ NFIT (NVDIMM Firmware Interface Table).',
  'Detta paket innehåller ett verktygsbibliotek för att hantera libnvdimm (non-volatile memory device) i Linuxkärnan.']),
 'ark': ('Arkivverktyg', [
  'Ark hanterar flera arkivformat, däribland tar, gzip, bzip2, rar och zip, samt CD-ROM-avbildningar. Med Ark kan man bläddra i, extrahera, skapa och ändra arkiv.',
  'Detta paket ingår i KDE:s modul för verktyg i Software Compilation.']),
 'libgtkmm-3.0-1t64': ('C++-bindningar för GTK+ (delade bibliotek)', [
  'Gtkmm är ett C++-gränssnitt för det populära grafiska biblioteket GTK+, API-version 3.0. Gtkmm ger C++-programmerare ett smidigt gränssnitt för att skapa grafiska användargränssnitt med GTK+:s flexibla objektorienterade ramverk. Bland funktionerna finns typsäkra återanropsfunktioner, gränssnittskomponenter som kan utökas genom arv och över 180 klasser som kan kombineras fritt för att snabbt skapa komplexa användargränssnitt.',
  'Detta paket innehåller delade bibliotek.']),
 'fonts-lato': ('Typsnittsfamilj utan seriffer', [
  'Detta paket tillhandahåller en typsnittsfamilj utan seriffer som formgivits av Lukasz Dziedzic. (”Lato” betyder ”sommar” på polska.) Typsnitten publiceras av upphovsmannens typsnittsföretag tyPoland under villkoren i Open Font License.']),
 'liblwp-mediatypes-perl': ('Modul för att avgöra medietyp för en fil eller URL', [
  'LWP::MediaTypes tillhandahåller funktioner för att hantera medietyper (även kallade MIME-typer) och kodningar. Mappningen från filändelser till medietyper definieras i filen media.types. Om filen ~/.media.types finns används den i stället. För bakåtkompatibilitet söker modulen även efter ~/.mime.types.']),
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
