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
EXPECTED_SOURCE = {'meson': '0cbd2190d44da2a8bdaa1c574badd18426f8cbbc66bf722f9889ce1816285a05', 'libklookandfeel6': '9a5b5e64f89883e721182b923a4b2b2e1d03ede3f90cd9964cce89866b9d9410', 'libkirigamiapp6': 'f5a97aaa6efecbec0b79156dc37fe8584046491c48890b1d521e2643d5d8b578', 'libcgi-fast-perl': '916e037a269322e57397857b390c873db2ce0d929aabd23750984bf83200363e', 'libmpcdec6': 'b3998c1cd9910d2500b164c40036b163508383c36d656dc2ef8ff4ff0e023552', 'libpng-tools': 'c32e4701e057db44e1d595d18a7bfd60f678a165f1ec470b7b92d4844cb1f63f', 'libgdiplus': '9c413c9d6730408869280e1ee0349c82b540f1b3ddedbf0f8e888b546dc8da96', 'libraqm0': '6fb43319b6c1d68c1cd032b3303efe14f01895074c672f86a953b48b0bad240a', 'python3-xxhash': '87fe9228b6a553741c4e78beafe1371411fb9b5c4f10689444a687ebd5328a60', 'python3-distlib': '1afa9599a39e7e6b65a36a28ae38629ba34edfb0c18d600636a5fc6e253548a7', 'libc6-dev-i386': 'e52f3eeb251910525fb17154a8e629b289606062738645d9c15c569c00ee60fe', 'libprocesscore11': '46c0546a98261c4f2dcb9a82d8682cfd04cec774e1276dddcc353087ceda3238', 'libjs-bootstrap': 'cc8c9a9a703f6a6739ced081096d76ef66ebdc72b09153bd11f742d37dda2bf2'}  # gitleaks:allow - public source SHA256
TEXT = {'meson': ['byggsystem för hög produktivitet', ['Meson är ett byggsystem som är utformat för att öka programmerares produktivitet. Det gör detta genom att tillhandahålla ett snabbt, enkelt och lättanvänt gränssnitt för modern programvaruutveckling.']], 'libklookandfeel6': ['hjälpbibliotek för Plasma Workspaces utseende och känsla', ['Detta lilla bibliotek tillhandahåller gemensamma hjälpfunktioner för att avgöra om ett globalt tema är ljust eller mörkt. Det används av konfigurationsmodulerna för utseende och känsla samt startsidan.', 'I framtiden kan biblioteket innehålla andra funktioner för globala teman. Till exempel skulle hanteraren för utseende och känsla kunna ligga där också.', 'Detta paket innehåller bibliotekets libklookandfeel-filer för Plasma Workspace.']], 'libkirigamiapp6': ['programbibliotek för Kirigami', ['Detta paket innehåller programbiblioteket för kirigami-addons.']], 'libcgi-fast-perl': ['CGI-underklass för arbete med FCGI', ['CGI::Fast är en underklass till CGI-objektet som skapas av CGI.pm. Den är särskilt anpassad för modulen FCGI, som gör CGI-skript mycket snabbare genom att göra dem till beständigt körande serverprocesser. Skript som utför tidskrävande initiering, såsom att läsa in stora moduler eller öppna beständiga databasanslutningar, får stora prestandaförbättringar.']], 'libmpcdec6': ['MusePack-avkodare – bibliotek', ['Musepack är ett ljudkomprimeringsformat med stark betoning på hög kvalitet. Det är inte förlustfritt, men har utformats för att vara transparent så att du inte kan höra skillnad mellan den ursprungliga wave-filen och den mycket mindre MPC-filen.', 'Det bygger på algoritmerna i MPEG-1 Layer-2/MP2, men har utvecklats snabbt och förbättrats avsevärt sedan 1997 och befinner sig nu på ett avancerat stadium där det innehåller kraftigt optimerad och patentfri kod.']], 'libpng-tools': ['PNG-bibliotek – verktyg (version 1.6)', ['libpng är ett bibliotek som implementerar ett gränssnitt för att läsa och skriva filer i PNG-format (Portable Network Graphics).', 'Detta paket innehåller ett program för att använda libpng från kommandoraden.']], 'libgdiplus': ['gränssnittsbibliotek för Monos System.Drawing', ['Detta paket innehåller en implementation som är kompatibel med GDI+-API:et och som behövs av Monos System.Drawing-bibliotek.']], 'libraqm0': ['bibliotek för komplex textlayout', ['Raqm är ett litet bibliotek med hjälpfunktioner för komplex textlayout. Det tillhandahåller för närvarande stöd för dubbelriktad text (med FriBiDi) och formning (med HarfBuzz), med korrekt indelning efter skriftsystem.', 'Detta paket innehåller de delade biblioteken.']], 'python3-xxhash': ['bindningar för xxHash (Python 3)', ['xxHash är en extremt snabb hash-algoritm som körs vid minnets hastighetsgräns. Den klarar hela testsviten SMHasher, som utvärderar hashfunktioners kollisions-, spridnings- och slumpmässighetsegenskaper. Koden är mycket portabel och hashvärdena är identiska på alla plattformar (little-endian och big-endian).', 'Detta paket installerar bindningarna för Python 3.']], 'python3-distlib': ['lågnivåkomponenter för Pythons distutils2/packaging', ['Distlib är ett bibliotek som implementerar lågnivåfunktioner för paketering och distribution av Python-program. Det är avsett att användas som grund för paketeringsverktyg från tredje part.']], 'libc6-dev-i386': ['GNU C-bibliotek – 32-bitars utvecklingsbibliotek för AMD64', ['Innehåller de symboliska länkar och objektfiler som behövs för att kompilera och länka program som använder C-standardbiblioteket. Detta är 32-bitarsversionen av biblioteket, avsedd för AMD64-system.']], 'libprocesscore11': ['bibliotek för systemövervakning – delat processcore-bibliotek', ['KSysGuard är ett program för att övervaka olika delar av ditt system eller något annat fjärrsystem med demonen KSysGuard (ksysgardd) installerad.', 'Detta paket innehåller det delade biblioteket libprocesscore.']], 'libjs-bootstrap': ['HTML-, CSS- och JS-ramverk', ['Bootstrap är ett populärt ramverk för HTML, CSS och JS för att utveckla responsiva webbprojekt med mobilanpassning i första hand.', 'Det innehåller grundläggande CSS- och HTML-mallar för typografi, formulär, knappar, tabeller, rutnät, navigering med mera.']]}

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
