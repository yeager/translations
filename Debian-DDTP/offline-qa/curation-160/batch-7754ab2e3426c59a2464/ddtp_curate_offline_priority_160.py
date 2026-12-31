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
EXPECTED_SOURCE = {'libkf6baloowidgets6': '2f8187985e7efa32bf8da68f2d12804941e614af4b722a918882739aaa4a37f5', 'python-matplotlib-data': 'f0a920a33198e872cb3f00aeb83fec0a37aff50fb661ed10a35b12037a1f086b', 'php-curl': '93d272002ecdf19c558cf64ee6f582b09c5205da30315a075c9e590b5f8f83f7', 'libimepinyin0': 'f51b3848998f9901e9ee496b22c3aeaea836af398286902ad9dd3d6f95b5a53a', 'libime-data': 'a258db3bfbee53222558392ebf07bd27b0e4c8969a977b58d736f96757887fa1', 'python3-ecdsa': 'c8d53369ea5e9a1ab7578ed1a33caa308a09f1c44b7ab3f913b4657006069d0d', 'libtirpc-dev': 'c804839c93c0bef178208f68a801c14ebb3f1b10d4c948e1ae6c0031cdba55d5', 'libwebp-dev': '683aa4b431f235bf0d603580aed2a1d9ce925ee988d2a07c17499fd0b2f4d617', 'tuned': '8d010f5d2db9777dd16cb3f89634242efce34ac497729cb3a5210d9e85acfaa2', 'postfix-mysql': '7485ccec353ef8880e4c297b9d877b8b72e331e5793abb6d4f88dc06d20117f7', 'libhyperscan5': '37b8a401ad1fe6ab37f47fc5a356d3eae7926c959c094a3c434b5aea6951320d', 'libgles-dev': 'a1e5796ba3a4f716546a82acf8ec08941232633430d490815de923bade23340f', 'f2fs-tools': '6315e7a0bd673b9db0b9d9f5b7507389d8239362a0306fee3f1c13519fbfdaee', 'apt-listbugs': '75a67527665232fbb8f1892a1eecc87ea4714e465372660c77c9d95468c59648'}  # gitleaks:allow - public source SHA256
TEXT = {'libkf6baloowidgets6': ['Widgetar för Baloo', ['Baloo är ett ramverk för sökning och hantering av metadata.', 'Detta paket innehåller grafiska widgetar för Baloo.']], 'python-matplotlib-data': ['Python-baserat ritsystem (data)', ['Matplotlib är ett ritbibliotek helt i Python som är utformat för att skapa diagram av publiceringskvalitet i Python med en syntax som användare av Matlab känner igen. Alla ritkommandon i pylab-gränssnittet kan nås antingen via ett funktionellt gränssnitt som är bekant för Matlab-användare eller ett objektorienterat gränssnitt som är bekant för Python-användare.', 'Detta paket innehåller arkitekturoberoende data för python-matplotlib.']], 'php-curl': ['cURL-modul för PHP [standardversion]', ['Detta paket tillhandahåller en cURL-modul för PHP.', 'PHP (en rekursiv akronym för PHP: Hypertext Preprocessor) är ett allmänt använt skriptspråk med öppen källkod för allmänna ändamål. Det lämpar sig särskilt för webbutveckling och kan bäddas in i HTML.', 'Detta är ett beroendepaket som beror på standardversionen av PHP, för närvarande 8.6.']], 'libimepinyin0': ['Allmän implementation av inmatningsmetoder (pinyin-bibliotek)', ['Libime är ett allmänt bibliotek för implementation av inmatningsmetoder. Det används främst av fcitx5, nästa generation av ramverket för inmatningsmetoder fcitx.', 'Detta paket tillhandahåller dess pinyin-bibliotek.']], 'libime-data': ['Allmän implementation av inmatningsmetoder (datafiler)', ['Libime är ett allmänt bibliotek för implementation av inmatningsmetoder. Det används främst av fcitx5, nästa generation av ramverket för inmatningsmetoder fcitx.', 'Detta paket tillhandahåller arkitekturoberoende datafiler.']], 'python3-ecdsa': ['Bibliotek för kryptografiska ECDSA-signaturer (Python 3)', ['Detta är en lättanvänd implementation av ECDSA-kryptografi (Elliptic Curve Digital Signature Algorithm), helt skriven i Python. Med biblioteket kan du snabbt skapa nyckelpar (signeringsnyckel och verifieringsnyckel), signera meddelanden och verifiera signaturerna. Nycklarna och signaturerna är mycket korta, vilket gör dem lätta att hantera och införliva i andra protokoll.', 'Detta paket innehåller modulen för Python 3.']], 'libtirpc-dev': ['Transportoberoende RPC-bibliotek – filer för utveckling', ['Detta paket innehåller en portning av Suns transportoberoende RPC-bibliotek till Linux. Biblioteket är avsett att ersätta RPC-koden i GNU:s C-bibliotek och tillhandahåller bland annat stöd för RPC (och därmed NFS) över IPv6.', 'Detta paket innehåller de filer som behövs för utveckling med libtirpc.']], 'libwebp-dev': ['Komprimering med förlust av digitala fotografiska bilder (utvecklingsfiler)', ['Bildkomprimeringsformat baserat på kodeken VP8. WebP använder det moderna komprimeringsformatet VP8 för att effektivt komprimera bilder för webben. En ytterligare storleksvinst på över 30 % jämfört med optimerad JPEG vid samma kvalitet är inte ovanlig.']], 'tuned': ['Demon för övervakning och adaptiv justering av systemenheter', ['Paketet tuned innehåller en demon som justerar systeminställningarna dynamiskt. Den gör det genom att regelbundet övervaka användningen av flera systemkomponenter. Utifrån informationen förs komponenterna sedan till mer eller mindre energisparande lägen för att anpassas till den aktuella användningen. För närvarande finns stöd endast för Ethernet-nätverk och ATA-hårddiskar.']], 'postfix-mysql': ['Stöd för MySQL-mappningar i Postfix', ['Postfix är Wietse Venemas e-posttransportagent, som finns i paketet postfix i Debian.', 'Detta paket tillhandahåller stöd för MySQL-mappningar i Postfix. Om du planerar att använda MySQL-mappningar med Postfix behöver du detta paket.']], 'libhyperscan5': ['Snabbt bibliotek för matchning av reguljära uttryck', ['Hyperscan är ett snabbt bibliotek för samtidig matchning av flera reguljära uttryck. Det följer syntaxen för det vanligt använda biblioteket libpcre, men är ett fristående bibliotek med ett eget C-API. Hyperscan använder hybridautomater för att samtidigt matcha ett stort antal reguljära uttryck, upp till tiotusentals, och för att matcha uttryck över dataströmmar. Hyperscan används vanligen i en uppsättning bibliotek för djup paketinspektion (DPI).', 'libhyperscan körs endast på processorer med åtminstone stöd för SSSE3.']], 'libgles-dev': ['Leverantörsneutralt bibliotek för fördelning av GL-anrop – GLES-utvecklingsfiler', ['Detta är en implementation av det leverantörsneutrala lagret för fördelning av anrop som fördelar OpenGL-API-anrop mellan flera leverantörer per bildskärm.', 'Detta paket tillhandahåller utvecklingsmiljön för att kompilera program mot GLES-biblioteken.']], 'f2fs-tools': ['Verktyg för Flash-Friendly File System', ['F2FS är ett nytt filsystem för Linux som riktar sig till lagringsenheter baserade på NAND-flashminne, till exempel SSD, eMMC och SD-kort. Det bygger på Log-structured File System (LFS).']], 'apt-listbugs': ['Verktyg som listar kritiska fel före varje APT-installation', ['apt-listbugs är ett verktyg som hämtar felrapporter från Debians felrapporteringssystem och listar dem. Det är särskilt avsett att anropas före varje installation eller uppgradering av APT för att kontrollera att den är säker.', 'Många utvecklare och användare föredrar Debians instabila version för dess nya funktioner och paket. APT, det vanliga uppgraderingsverktyget, kan göra systemet obrukbart genom att installera ett felaktigt paket.', 'apt-listbugs listar kritiska felrapporter från Debians felrapporteringssystem. Kör det inifrån APT-sessionen för att se om en installation eller uppgradering är känd för att vara osäker.']]}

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
