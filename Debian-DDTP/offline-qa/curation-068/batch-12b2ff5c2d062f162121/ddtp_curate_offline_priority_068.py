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
EXPECTED_SOURCE = {'muffin-common': '51494a43d02f174de1ee2bd1441268ed79754085aed240febb6fc86132057dec', 'fonts-crosextra-carlito': '090d3919a1b77f3a3a03e352ac60751b217739c2b21da54b4398bab0810d9966', 'gir1.2-timezonemap-1.0': '13758a22b15404fa463152ab998072c73e3c04a9e92cde488563389406ba8c2e', 'libtimezonemap1': '782e6fc52128559301e2c7bf299b09b376ff0f33e358e2f87529a0281ec5ee88', 'libaccountsservice1': '3ad800d98151938e40b58dfea0eb2aeeecd3723df220261fec763a015a0e67bc', 'node-lru-cache': 'c8568894d8be3d8a41cc0db256e58d6c634cb772ded3d6f62b04c54ee23ec5a2', 'libmatemixer-common': 'f8c9e911c088e23e5678c9c87605b120aabb5d1301bf970493d1a4100d3b06f6', 'libkf5package5': 'b535ecdd0d3046e15a00fb103edb8290f6692c7f8afa8d69db766b8d906f29b8', 'libuno-purpenvhelpergcc3-3t64': '71d38fdf161599167449f00d19b63f8720b8423093915e232091797eb737df99', 'libmatekbd-common': '95e992dde2ba318e8d2cb4910e1e075148f210ce50218eebebb7c7c904d8914d'}  # gitleaks:allow - public source SHA256
TEXT = {'muffin-common': ('Fönster- och komposithanterare (datafiler)', ['Muffin är en fönsterhanterare som också utför kompositering. Den bygger på GTK+ och Clutter och används i skrivbordsmiljön Cinnamon.', 'Detta paket innehåller de gemensamma filerna.']), 'fonts-crosextra-carlito': ('Serifritt typsnitt med samma mått som Calibri', ['Carlito har samma mått som typsnittet Calibri. Carlito finns i rak, fet, kursiv och fet kursiv stil. Familjen täcker latinska, grekiska och kyrilliska tecken (dock inte fullständigt) med omkring 2 000 glyfer. Den har samma teckentäckning som Calibri. Detta seriffri typsnittsfamilj bygger på Lato.']), 'gir1.2-timezonemap-1.0': ('Typelib-gränssnitt för libtimezonemap', ['Widget för en tidszonskarta i GTK+3.', 'Andra paket kan använda detta paket för att generera dynamiska bindningar till libtimezonemap1 med GIRepository-formatet.']), 'libtimezonemap1': ('Tidszonskartwidget för GTK+3', ['Widget för en tidszonskarta i GTK+3.', 'Detta paket innehåller de delade biblioteksfilerna.']), 'libaccountsservice1': ('Fråga efter och ändra användarkontoinformation – delade bibliotek', ['Projektet AccountService tillhandahåller en uppsättning D-Bus-gränssnitt för att fråga efter och ändra användarkontoinformation samt en implementation av dessa gränssnitt baserad på kommandona useradd, usermod och userdel.', 'Detta paket tillhandahåller de delade biblioteken för AccountService.']), 'node-lru-cache': ('LRU-cacheobjekt för Node.js', ['Ett cacheobjekt som tar bort de objekt som använts minst nyligen. Detta är Node.js-modulen.', 'Node.js är en händelsebaserad JavaScript-motor på serversidan.']), 'libmatemixer-common': ('Mixerbibliotek för MATE-skrivbordet (gemensamma filer)', ['Mixerbibliotek för MATE-skrivbordet. Det tillhandahåller ett abstrakt API för åtkomst till mixerfunktioner i ljudsystemen PulseAudio, ALSA och OSS.', 'Detta paket innehåller de arkitekturoberoende filerna.']), 'libkf5package5': ('Ramverk för hantering av icke-binära resurser', ['KPackage tillhandahåller klasser för program som hanterar användarinstallerbara paket med icke-binära resurser.', 'Detta paket ingår i KDE Frameworks 5.']), 'libuno-purpenvhelpergcc3-3t64': ('LibreOffice UNO-körmiljö – stöd för ”purpose environment”', ['Uno Runtime Environment (URE) är den välkända UNO-komponentmodellen från LibreOffice, paketerad som en fristående produkt.', 'Det erbjuder en flexibel komponentmodell med låg overhead som lämpar sig särskilt väl för, men inte är begränsad till, att kombinera komponenter skrivna i olika programspråk och utvecklade av olika parter i ett program. Den kan användas för att skapa alla slags program inom alla tillämpningsområden du kan föreställa dig.', 'Detta paket innehåller ett bibliotek med stöd för att implementera så kallade ”purpose environments”.']), 'libmatekbd-common': ('MATE-bibliotek för tangentbordskonfiguration (gemensamma filer)', ['libmatekbd erbjuder ett API för att hantera tangentbordet i MATE-program.', 'libmatekbdui erbjuder ett API för att visa ett grafiskt gränssnitt för libmatekbd-operationer.', 'Detta paket innehåller de arkitekturoberoende filerna.'])}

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
