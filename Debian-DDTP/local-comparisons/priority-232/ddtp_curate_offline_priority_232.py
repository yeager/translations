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
EXPECTED_SOURCE = {'php-slim-psr7': 'ba362e1765303b02a623d32567e7262eb65a64571fbd42b8ee764c4254ce3565', 'papers-common': '2d7dc8ee5f5f2d3ab60699df5aaed645df6fd1b21b34218c72a758d852a94667', 'fcitx5-chinese-addons-data': '94e6cd5bb27f179be84bfae84aecb9e538b8532c6e9239d3a3e2b5114837907b', 'java-wrappers': 'a2a4164262a2774068ef38be21147850f5a2ae374d21a49553ffea9616d66392', 'libcommons-io-java': '14666ec0048714dc750d43a511718647c858533c16713fed888dd72e9b39f080', 'libconvert-uulib-perl': 'eb3939b91ab4cdfe09efa84225b9b8f8506e9ddcbf27e18c02c24cc150bd8b94', 'virtiofsd': 'b1b55953a6f1b375081e2079816679d13a7f24d42a7b66551ed4feee9da89652', 'python3-jaraco.collections': '799b3a21c0ff94a438bdebb4af6da66adb62208dfad6ce87c7c7e1a256492046'}
TEXT = {'php-slim-psr7': ['Strikt PSR-7-implementering som används av Slim Framework', ['Det här biblioteket kan användas med andra bibliotek som är kompatibla med PSR-7-standarden.', 'PSR-7 är en uppsättning gemensamma gränssnitt som definieras av PHP Framework Interop Group. Dessa gränssnitt representerar HTTP-meddelanden och URI:er som används för HTTP. Standarden hjälper till att normalisera en begäran och hantera ett svar.']], 'papers-common': ['PDF-dokumentvisare för GNOME – gemensamma filer', ['Papers är en enkel dokumentvisare med stöd för flera sidor. Den kan visa och skriva ut serietidningsarkiv (CBR, CBT, CBZ, CB7), DjVu-, PDF- (Portable Document Format) och TIFF-filer. Om dokumentet stöder det går det också att söka efter text, kopiera text till urklipp, navigera med hypertext och använda bokmärken i innehållsförteckningen.', 'Detta paket innehåller arkitekturoberoende filer för Papers.']], 'fcitx5-chinese-addons-data': ['Kinesiskt tillägg för fcitx5 (gemensamma datafiler)', ['För kinesisktalande fcitx5-användare ger fcitx5-chinese-addons stöd för inmatningsmetoderna pinyin och tabellbaserad inmatning på kinesiska.', 'Det här paketet innehåller arkitekturoberoende gemensamma datafiler som används av fcitx5-chinese-addons.']], 'java-wrappers': ['Omslag för körbara Java-filer', ['Omslagsskript för körbara Java-filer.', 'Det här paketet kan användas av dem som paketerar Javaprogram för att tillhandahålla identifiering av Javas körningsmiljö, sökning efter jar-filer och ett enhetligt användargränssnitt (felsökning, miljövariabler).']], 'libcommons-io-java': ['Vanliga användbara I/O-klasser', ['Commons-IO innehåller verktygsklasser, ströminplementeringar, filfilter och klasser för byteordning.']], 'libconvert-uulib-perl': ['Perl-gränssnitt till biblioteket uulib (även känt som uudeview/uuenview)', ['Convert::UUlib är ett mångsidigt och kraftfullt avkodnings- och kodningsbibliotek för en rad olika kodningar som används i Usenet och e-post (uuencode, xxencode, b64, binhex med flera).', 'Biblioteket innehåller en rad heuristiska metoder för att tillförlitligt avkoda alla filer som finns i indatafilerna, oavsett om de ingår i en enda e-postmapp eller är spridda över hundratals filer. Dess tvåstegsarkitektur gör det möjligt att avkoda hundratals megabyte i ett svep utan att använda mycket virtuellt minne.']], 'virtiofsd': ['Vhost-user-enhetsdemon för virtio-fs', ['virtiofsd är en demon för att dela värdkataloger med en virtuell maskin eller annan gäst med hjälp av virtio-fs. Den är utformad för att fungera med QEMU:s --device vhost-user-fs-pci, men bör fungera med alla virtuella maskinmonitorer (VMM) som stöder vhost-user.']], 'python3-jaraco.collections': ['Modeller och klasser som kompletterar stdlib-modulen ”collections”', ['Jaraco.collections tillhandahåller ytterligare modeller och klasser i samma anda som stdlib:s collections. De behövs främst som beroenden för andra projekt, däribland cherrypy.']]}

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
