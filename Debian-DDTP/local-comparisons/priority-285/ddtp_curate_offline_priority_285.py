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
EXPECTED_SOURCE = {'libime-data-language-model': '3e6181b836abf5453589a9e5cf668238ee892c834005fb1819d8e14cdf501282', 'libjbig-dev': '0093cc341b052b0576c3049ae967eb2b0fb28dce62b1ab22d42539c5fb8f2f00', 'fcitx5-frontend-gtk3': 'f1d1fa73741b19911c5fc31c4cda08205aacd315d0141ef86311bb31059c7d56', 'python3-img2pdf': 'd6b2fe0d9d4adba2945fca38cede46ee6368121d52415c74ba72d42c801ee1cd', 'libreoffice-plasma': 'a36ecaa8367a0e9387084e76445ac5e9eaf3c5b601e6a95901001016fd9a0e2b', 'libairspyhf1': '2173081ac8c81588cba2785e27e692d47c128da9c34b73985400408d179e3f01'}  # gitleaks:allow (public source SHA-256 hashes)
TEXT = {'libime-data-language-model': ['Generell implementation av inmatningsmetoder (språkmodell)', ['Libime är ett generellt bibliotek för att implementera inmatningsmetoder. Det används främst av fcitx5, nästa generation av fcitx ramverk för inmatningsmetoder.', 'Detta paket tillhandahåller arkitekturberoende språkmodeller.']], 'libjbig-dev': ['Utvecklingsfiler för JBIGkit', ['JBIG-KIT tillhandahåller ett portabelt bibliotek med funktioner för komprimering och dekomprimering och ett dokumenterat gränssnitt som enkelt kan inkluderas i program för bild- eller dokumentbehandling.', 'Detta paket innehåller bibliotekets headerfiler.', 'Observera att paketet inte innehåller något statiskt länkat bibliotek. Det som tidigare var två bibliotek med en gemensam fil har slagits samman till ett bibliotek (libjbig).']], 'fcitx5-frontend-gtk3': ['Inmatningsmodul för GTK3 till fcitx5', ['Fcitx5 är nästa generation av fcitx ramverk för inmatningsmetoder. Det ger en behaglig och modern inmatningsupplevelse med intuitiva grafiska konfigurationsverktyg. Ramverket är mycket utbyggbart och stöder GTK+ och Qt, DBus-gränssnitt, en mängd skrivbordsmiljöer och ett utvecklarvänligt API.', 'Bland de nya funktionerna finns stöd för både Wayland och Xorg samt möjligheten att efterlikna IBus Input Method Framework för att ge bättre kompatibilitet mellan olika Linux-distributioner och skrivbordsmiljöer.', 'Detta paket tillhandahåller fcitx5:s inmatningsmodul. Användare av GTK3-baserade program rekommenderas starkt att installera paketet för bättre stöd för inmatningsmetoder.']], 'python3-img2pdf': ['Förlustfri konvertering av rasterbilder till PDF (bibliotek)', ['Modulen tar en lista med rasterbilder och skapar en PDF-fil där bilderna bäddas in. JPEG- och JPEG2000-bilder inkluderas utan omkomprimering. Rasterbilder i andra format inkluderas med zip/flate-kodning, vilket vanligen ökar den resulterande storleken eftersom format som PNG komprimeras bättre än PDF, som bara zip/flate-komprimerar RGB-data. Modulen kan därför förlustfritt lägga in bilder i en PDF-behållare med ett förhållande mellan kvalitet och filstorlek som vanligen är bättre för JPEG och JPEG2000 eller lika bra för andra format som med befintliga verktyg.', 'Detta paket innehåller Python-biblioteket.']], 'libreoffice-plasma': ['Kontorsprogramsvit – viss Plasma-integrering', ['LibreOffice är en fullfjädrad kontorsprogramsvit som ger en närmast direkt ersättning för Microsoft(R) Office.', 'Detta paket innehåller viss mindre Plasma-integrering, såsom AppData och integrering av ”Skapa ny...”.']], 'libairspyhf1': ['HF+VHF-mjukvarudefinierad radiomottagare – bibliotek', ['Airspy HF+ är en programvarudefinierad radio med öppen källkod som kan ta emot 9 kHz till 31 MHz och 60 MHz till 260 MHz. Den är en höghastighetsenhet för USB som får ström från USB-bussen.', 'Detta paket innehåller det delade biblioteket.']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared','local_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check','qa_pending') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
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
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared','local_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
