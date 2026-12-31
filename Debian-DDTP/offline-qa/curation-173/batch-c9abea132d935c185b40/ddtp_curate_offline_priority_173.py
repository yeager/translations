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
EXPECTED_SOURCE = {'qemu-block-extra': '915207f4a84136a0fb06c6537ccc21ebf4450cb948e4f487b632f9ba3aa20911', 'libcolord-gtk4-1t64': '87fa3cb1564e0291c0ac20d807f138b9893e12a00be36fc487edf9b9aa295bfe', 'python3-nautilus': '5b7275ad30e4cb8a81543e5a991fecd08de8cc9334d10de7eab5998eb8787a7f', 'librevenge-0.0-0': 'e22e06c48e2dc367cd497c2e1a94e623ac84c4cd7334939c03e1ca55c7d5cb48', 'r-cran-httpuv': '0c5d74b6be9edfe6a6f16654b6cd1d788c60e8b0aedf181befdc626d9950a1ac', 'mate-calc': '540d510fc1b9d5f77d8e369a390f6a6551c3eaf61dc1ea20a540e6dd55b454b9', 'mate-calc-common': 'a93887acd6a2007b2f52116a3250dbb87eee2ba7dedea2acab5cad13a3fac6b6'}  # gitleaks:allow - public source SHA256
TEXT = {'qemu-block-extra': ['extra bakändesmoduler för blockenheter till qemu-system och qemu-utils', ['QEMU är en snabb processoremulator. Paketet stöder för närvarande emulering av Alpha, ARM, CRIS, i386, LoongArch, M68k (ColdFire), MicroBlaze, MIPS, PowerPC, RISC-V, S390x, SH4, SPARC, x86-64, Xtensa och andra arkitekturer. Genom dynamisk översättning uppnår det rimlig hastighet samtidigt som det är lätt att porta till nya värdprocessorer.', 'Detta paket tillhandahåller extra bakändesmoduler för blockenheter till emuleringen i qemu-system och till qemu-img från paketet qemu-utils. De används sällan och har ytterligare beroenden.']], 'libcolord-gtk4-1t64': ['GTK 4-hjälpbibliotek för samverkan med colord', ['colord är en systemtjänst som gör det enkelt att hantera, installera och skapa färgprofiler för korrekt färghantering av in- och utenheter.', 'Detta är ett GTK 4-hjälpbibliotek för samverkan med colord. Det är användbart både för program som behöver färghantering och för program som vill utföra färgkalibrering.', 'Detta paket innehåller körningsbiblioteken.']], 'python3-nautilus': ['Python-bindning för Nautilus-komponenter (Python 3-version)', ['Python-bindning för Nautilus som gör det möjligt att skriva tillägg för Nautilus egenskapssidor och menyobjekt i Python.', 'Detta paket innehåller Python 3-versionen av biblioteket.']], 'librevenge-0.0-0': ['grundbibliotek för att skriva dokumentfilter', ['librevenge är ett grundbibliotek för att skriva importfilter för dokument. Det har gränssnitt för textdokument, vektorgrafik, kalkylblad och presentationer.']], 'r-cran-httpuv': ['serverbibliotek för HTTP och WebSocket', ['Tillhandahåller stöd på låg nivå för socketar och protokoll för att hantera HTTP- och WebSocket-förfrågningar direkt från R. Det är främst avsett som byggsten för andra paket och gör det inte särskilt enkelt att skapa kompletta webbprogram med enbart httpuv. httpuv bygger på C-biblioteken libuv och http-parser, som båda utvecklades av Joyent, Inc. (Se filen LICENSE för licensinformation om libuv och http-parser.)']], 'mate-calc': ['kalkylator för MATE-skrivbordet', ['mate-calc är en kraftfull grafisk kalkylator med finansiella, logiska och vetenskapliga lägen. Den använder ett paket för beräkningar med multipel precision för att ge hög noggrannhet.']], 'mate-calc-common': ['kalkylator för MATE-skrivbordet (gemensamma filer)', ['mate-calc är en kraftfull grafisk kalkylator med finansiella, logiska och vetenskapliga lägen. Den använder ett paket för beräkningar med multipel precision för att ge hög noggrannhet.', 'Detta paket innehåller de arkitekturoberoende filerna.']]}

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
