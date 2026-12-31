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
EXPECTED_SOURCE = {'python3-qtpy': '074f8d5170cddd571f29291bc87d16bbad62ddab4c6b006163aafd753d288ad3', 'incus-base': 'f128fe48d8946eb368d47c456b3ee31353339e53288de022058371ca60a19fc1', 'libmunge2': '2445160dda211b6b04cb323fcdd6f6d973a6eb01772effd91677667f120d5ab3', 'mozc-data': '41c5ea04b0ee459e8607fdb2e430309d862a49a3843fde62bdaeb8ba83a3585c', 'python3-bitstring': 'f1069bed6f5afc9075732b1e500647c2d8898a9772b7b8dfdb292553bbe1e33f', 'libfcitx5-qt-data': '5c3b63fbe0a243b1e519caa9403bb8cd64bf123fec883c98d927661e9bac34e1'}  # gitleaks:allow - public source SHA256
TEXT = {'python3-qtpy': ['abstraktionslager för PySide2/PySide6/PyQt5/PyQt6 (Python 3)', ['QtPy (uttalas som ”cutie pie”) är ett litet abstraktionslager som gör det möjligt att skriva program med ett enda API-anrop till antingen PyQt eller PySide. QtPy tillhandahåller också en uppsättning ytterligare QWidgets.', 'Det stöder PyQt5, PyQt6, PySide2 och PySide6 med PyQt5:s struktur, där modulen QtGui har delats upp i QtGui och QtWidgets. Du skriver koden som om du använde PyQt5 men importerar från QtPy i stället för PyQt5.', 'Detta paket innehåller Python-modulerna för QtPy utan beroenden till några Qt-verktygslådepaket, eftersom paketet som använder QtPy behöver bero på de nödvändiga paketen. Variantpaketen python3-qtpy-pyqt6 och python3-qtpy-pyside6 kan användas för att installera alla verktygslådepaket om det är lämpligt för ditt program.']], 'incus-base': ['behållarhanteraren Incus – bakgrundsprocess (endast behållare)', ['Incus är en modern hanterare för systembehållare, programbehållare och virtuella maskiner. Den tillhandahåller en molnliknande miljö, skapar instanser från färdiga avbilder eller valfritt Docker-register (OCI) och erbjuder många funktioner, bland annat möjligheten att sammanföra servrar i ett kluster utan avbrott.', 'Den stöder flera olika lokala eller fjärrbaserade lagringsalternativ, traditionella eller helt distribuerade nätverk och de vanligaste molnfunktionerna, däribland ett fullständigt REST-API och integration med vanliga verktyg som Ansible, Terraform/OpenTofu, Packer och Kubernetes Cluster API.', 'Detta paket innehåller bara det som behövs för att köra systembehållare och programbehållare (Docker/OCI).']], 'libmunge2': ['autentiseringstjänst för autentiseringsuppgifter – bibliotekspaket', ["MUNGE (MUNGE Uid 'N' Gid Emporium) är en autentiseringstjänst för att skapa och validera autentiseringsuppgifter. Den låter en process autentisera UID och GID för en annan lokal eller fjärransluten process inom en grupp värdar med gemensamma användare och grupper. Dessa värdar bildar en säkerhetsdomän som definieras av en gemensam kryptografisk nyckel.", 'Detta paket innehåller det delade bibliotek som krävs för att köra program som använder MUNGE.']], 'mozc-data': ['inmatningsmetoden Mozc – datafiler', ['Mozc är en japansk inmatningsredigerare (IME) utformad för flera plattformar som Chromium OS, Windows, Mac och Linux.', 'Detta paket tillhandahåller de nödvändiga datafilerna.', 'Detta projekt med öppen källkod har sitt ursprung i Google Japanese Input.']], 'python3-bitstring': ['Python-modul för hantering av binärdata (Python 3)', ['Bitstring är en modul skriven helt i Python som är utformad för att göra det så enkelt och naturligt som möjligt att skapa och analysera binärdata.', 'Bitsträngar kan skapas från heltal (med stor eller liten byteordning), hexadecimala, oktala och binära värden, strängar eller filer. Med enkla funktioner eller skivningsnotation kan de bland annat delas upp, sammanfogas, vändas, infogas i och skrivas över. De kan också läsas från, genomsökas, ersättas i och navigeras i på samma sätt som en fil eller ström.', 'Detta paket innehåller Python 3-versionen av modulen.']], 'libfcitx5-qt-data': ['Qt-bibliotek och inmatningsmodul för fcitx5 (datafiler)', ['Fcitx5 är nästa generation av ramverket för inmatningsmetoder fcitx. Det erbjuder en modern och behaglig inmatningsupplevelse med intuitiva grafiska konfigurationsverktyg. Ramverket är mycket utbyggbart med stöd för GTK+- och Qt-verktygslådorna, D-Bus-gränssnitt, många olika skrivbordsmiljöer och ett utvecklarvänligt API.', 'Några av de nya funktionerna är stöd för både Wayland och Xorg samt förmågan att efterlikna IBus Input Method Framework för att ge bättre kompatibilitet mellan olika Linux-distributioner och skrivbordsmiljöer.', 'Detta paket tillhandahåller de gemensamma datafilerna för fcitx5-qt.']]}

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
