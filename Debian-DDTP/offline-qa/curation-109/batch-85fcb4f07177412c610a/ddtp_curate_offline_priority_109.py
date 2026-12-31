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
EXPECTED_SOURCE = {'pcp-conf': '250a3e4740cc1d64db9853268ef9e06894fea215f3be5b3c5c45af8ad9245bed', 'gir1.2-eom-1.0': 'a4256d27a25bb9e20921f71fe796a3d9f2e94d19b6afa5b623bf61cf7171e54c', 'python3-zstandard': '8346b61b2d23a6e524c400c4bfe90159f1abf81aa9fa821e33ab392f159c1f4e', 'libwayland-bin': '11ad73361503b5a1a0f97b4314076231674f3c1871c00ed082d83700be573bfd'}  # gitleaks:allow - public source SHA256
TEXT = {'pcp-conf': ('körkonfiguration för Performance Co-Pilot', ['Paketet pcp-conf innehåller viktiga konfigurationsfiler för körning som krävs av alla program och bibliotek i verktygslådan Performance Co-Pilot (PCP).', 'Performance Co-Pilot tillhandahåller en gemensam abstraktion för alla relevanta prestandadata i ett system och låter klientprogram enkelt hämta och bearbeta valfri delmängd av dessa data.']), 'gir1.2-eom-1.0': ('GObject-introspektionsdata för eom', ['eom, eller Eye of MATE, är en enkel bildvisare för skrivbordet MATE som använder biblioteket gdk-pixbuf. Det kan hantera stora bilder och zooma och rulla med konstant minnesanvändning. Målen är enkelhet och att följa standarder.', 'Detta paket innehåller introspektionsdata för eom.', 'Det kan användas av paket som använder GIRepository-formatet för att generera dynamiska bindningar.']), 'python3-zstandard': ('Python-bindningar för Zstandard-biblioteket', ['Detta projekt tillhandahåller Python-bindningar för att använda komprimeringsbiblioteket Zstandard. Ett C-tillägg och ett CFFI-gränssnitt tillhandahålls.', 'Projektets främsta mål är att ge ett omfattande gränssnitt till det underliggande C-API:et genom ett Python-anpassat gränssnitt utan att ge avkall på prestanda. Det innebär att exponera de flesta av C-API:ets funktioner och dess flexibilitet utan att ge avkall på den användbarhet eller säkerhet som Python erbjuder.', 'Zstandard, eller förkortat zstd, är en snabb förlustfri komprimeringsalgoritm inriktad på realtidskomprimering med komprimeringsgrader på zlibs nivå eller bättre.']), 'libwayland-bin': ('infrastruktur för Wayland-kompositörer – körbara verktyg', ['Wayland är ett protokoll för kommunikation mellan en kompositör och dess klienter samt en C-biblioteksimplementation av protokollet. Kompositören kan vara en fristående visningsserver som körs på Linux-kärnans grafiklägesinställning och evdev-inmatningsenheter, ett X-program eller själv en Wayland-klient. Klienterna kan vara traditionella program, X-servrar (utan rotfönster eller i helskärm) eller andra visningsservrar.', 'Detta paket innehåller de körbara utvecklingsverktygen.'])}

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
  if name == 'kde-config-screenlocker':
   parts = long.split('\n .\n')
   parts[3] = (' Information om PAM finns på dess webbplats\n'
               '       http://www.kernel.org/pub/linux/libs/pam/\n'
               ' Trots webbadressen är informationen inte specifik för Linux.')
   long = '\n .\n'.join(parts)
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
