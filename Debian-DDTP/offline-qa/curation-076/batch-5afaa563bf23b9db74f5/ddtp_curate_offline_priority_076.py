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

# Exact source revisions used for this curated batch.
EXPECTED_SOURCE = {'libkf5kiontlm5': 'c4e1b9e4e84ab58a399f7f571922e881fbd468bd910803e46fb974783a354251', 'libfakeroot': '8f091426b0f5a9a89dab8bc232bcd64141f483a19d5efb8b5dfc01aa1a938dc0', 'crun': 'a0aaf607d32c856f4cef6291846c4493049e02dabae6036af6e38cef64c277d3', 'default-jre-headless': 'd6409d00429e066b79c60aec6889c1206b5c2661c1d536c24de9b5479da645ad', 'fonts-vlgothic': '2558425926ec55ae1fd236293543d0cfa37f7679b797b25748c80a0c4e536a18', 'libboost-program-options1.92.0': '25e6e471cc9122ca0fab9cf34352a257bdc9517a56b8149e2e318c681e06e2a2', 'libraw25': '626a03cdf1f000313a260fff68d1e2927b48211ad0514a59e8d3b93e7654d30d', 'libboost-thread1.92.0': 'b4e65939b4c4ba00f6f79baffd7861f4be1cdd1b0de55167d495e435dfbf0ae9', 'libconfig++15': 'c363c9a551318d7d2175ab7651014defedc384f84a18559abeac5ec9d4837c02', 'ansible-core': '0bdc30a2637cf3f9583d2d28773c2b502cd7ecfa33242aa506a095fc4e5679af', 'libfmt12': '1389fe8a56f7b1e950d5878b842aa99da7b904197ac15a22b873466620024e91'}  # gitleaks:allow - public source SHA256 digests

# Exact English revision, and reviewed translations keyed by literal CTAN names.
EXPECTED_SOURCE = {'texlive-pstricks': '7fb881b4811902764cb7e46e5f0762e016cd3bd92c7658782de6cfa9afe3e1db'}  # gitleaks:allow - public source SHA256
ENTRIES = {'auto-pst-pdf': 'Omslag för pst-pdf med vissa psfrag-funktioner', 'bclogo': 'Skapa färgglada boxar med logotyper', 'dsptricks': 'Makron för diagram inom digital signalbehandling', 'luapstricks': 'PSTricks-bakände för LuaLaTeX', 'makeplot': 'Enkla diagram från Matlab i LaTeX', 'pdftricks': 'Stöd för PSTricks i pdfTeX', 'pdftricks2': 'Använd PSTricks i pdfTeX', 'pedigree-perl': 'Skapa TeX-filer med släktträd från CSV', 'psbao': 'Rita Bao-diagram', 'pst-2dplot': 'PSTricks-paket för att rita tvådimensionella kurvor', 'pst-3d': 'PSTricks-paket för lutning och andra pseudotredimensionella effekter', 'pst-3dplot': 'Rita tredimensionella objekt i parallellprojektion med PSTricks', 'pst-abspos': 'Placera objekt på en absolut position', 'pst-am': 'Simulering av modulering och demodulering', 'pst-antiprism': 'PSTricks-relaterat paket som ritar ett antiprisma', 'pst-arrow': 'Speciella pilar för PSTricks', 'pst-art': '', 'pst-asr': 'Sätt autosegmentella representationer för lingvister', 'pst-bar': 'Skapa stapeldiagram med PSTricks', 'pst-barcode': 'Skriv ut streckkoder med PostScript', 'pst-bezier': 'Rita Bézierkurvor', 'pst-blur': 'PSTricks-paket för ”suddiga” skuggor', 'pst-bspline': 'Rita kubiska B-splinekurvor och interpolationer', 'pst-calculate': 'Stöd för flyttalsoperationer på LaTeX-nivå', 'pst-calendar': 'Rita kalendrar på ”fina” sätt', 'pst-chladni': 'Rita vibrationerna hos cirkulära plattor med fria kanter', 'pst-cie': 'CIE-färgrymd', 'pst-circ': 'PSTricks-paket för att rita elektriska kretsar', 'pst-coil': 'PSTricks-paket för spolar med mera', 'pst-contourplot': 'Rita implicita funktioner med algoritmen ”marching squares”', 'pst-cox': 'Rita regelbundna komplexa polytoper med PSTricks', 'pst-dart': 'Rita darttavlor', 'pst-dbicons': 'Stöd för att rita entitetsrelationsdiagram', 'pst-diffraction': 'Skriv ut diffraktionsmönster från olika öppningar', 'pst-electricfield': 'Rita elektriska fältlinjer och ekvipotentiallinjer med PSTricks', 'pst-electrolysis': 'PSTricks-exempelbilder för elektrolys', 'pst-ellipsoid': 'Rita ellipsoider i 3D', 'pst-eps': 'Skapa EPS-filer från PSTricks-figurer', 'pst-eqhz': 'Överlagring av horisontella och ekvatoriella koordinatsystem', 'pst-eucl': 'Euklidisk geometri med PSTricks', 'pst-exa': 'Sätt PSTricks-exempel med kod', 'pst-feyn': 'Rita grafiska element för Feynmandiagram', 'pst-fill': 'Fyll eller täck områden med mönster med PSTricks', 'pst-fit': 'Makron för kurvanpassning', 'pst-flags': 'Rita länders flaggor', 'pst-fourbarlinkage': 'Rita fyrlänksmekanismer', 'pst-fr3d': 'Rita tredimensionella inramade boxar', 'pst-fractal': 'Rita fraktaler', 'pst-fun': 'Rita ”roliga” objekt med PSTricks', 'pst-func': 'PSTricks-paket för att rita matematiska funktioner', 'pst-gantt': 'Rita Gantt-diagram med PSTricks', 'pst-gears': 'Rita invändiga och utvändiga kugghjul', 'pst-geo': 'Geografiska projektioner', 'pst-geometrictools': 'PSTricks-paket för att rita geometriska verktyg', 'pst-gr3d': 'Tredimensionella rutnät med PSTricks', 'pst-grad': 'Fyll med färgtoningar med PSTricks', 'pst-graphicx': 'graphicx kompatibelt med PSTricks för Plain TeX', 'pst-hertz': 'Rita det elektromagnetiska fältet från en hertzdipol', 'pst-hsb': 'Kurvor med kontinuerliga färger', 'pst-hyperboloid': 'Rotera en hyperbel för att visa geometriska objekt', 'pst-hypertiling': 'Hyperboliska plattsättningar med PSTricks', 'pst-infixplot': 'Använd PSTricks diagramfunktioner med infixuttryck i stället för RPN', 'pst-intersect': 'Beräkna skärningspunkter mellan godtyckliga kurvor', 'pst-jtree': 'Sätt komplexa träd för lingvister', 'pst-kepler': 'Modeller av Johannes Keplers världsbild', 'pst-knot': 'PSTricks-paket för att visa knutar', 'pst-labo': 'Rita föremål för kemilaboratorier', 'pst-layout': 'Makron för sidlayout baserade på PSTricks-paket', 'pst-lens': 'Linser med PSTricks', 'pst-light3d': 'Tredimensionella ljuseffekter (PSTricks)', 'pst-lsystem': 'Skapa bilder baserade på ett L-system', 'pst-magneticfield': 'Rita ett magnetfält med PSTricks', 'pst-marble': 'PSTricks-paket för att rita marmormönster', 'pst-massspring': 'Skapa animationer för två massor som är förbundna med en fjäder', 'pst-math': 'Utöka PostScripts matematiska operatorer för användning med PSTricks', 'pst-mirror': 'Bilder på en sfärisk spegel', 'pst-moire': 'PSTricks-paket för att rita moirémönster', 'pst-node': 'Noder och nodförbindelser i PSTricks', 'pst-nutation': 'Jordens rotation, precession och nutation', 'pst-ob3d': 'Tredimensionella objekt med PSTricks', 'pst-ode': 'Lös begynnelsevärdesproblem för system av ordinära differentialekvationer', 'pst-optexp': 'Rita optiska försöksuppställningar', 'pst-optic': 'Rita optikdiagram', 'pst-osci': 'Oscgoner med PSTricks', 'pst-ovl': 'Skapa och hantera grafiska överlägg', 'pst-pad': 'Rita enkla fästsystem med PSTricks', 'pst-pdf': 'Skapa PDF-versioner av grafik genom bearbetning mellan körningar', 'pst-pdgr': 'Rita medicinska släktträd med PSTricks', 'pst-perspective': 'Rita perspektivvyer med PSTricks', 'pst-platon': 'Platonska kroppar i PSTricks', 'pst-plot': 'Rita data med PSTricks', 'pst-poker': 'Rita pokerkort', 'pst-poly': 'Polygoner med PSTricks', 'pst-pulley': 'Rita trissor med PSTricks', 'pst-qtree': 'Enkel syntax för träd', 'pst-rputover': 'Placera text över objekt utan att dölja bakgrundsfärger', 'pst-rubans': 'Rita tredimensionella band', 'pst-shell': 'Rita snäckskal', 'pst-sigsys': 'Stöd för områden inom signalbehandling', 'pst-slpe': 'Avancerade färgtoningar', 'pst-solarsystem': 'Rita solsystemet för ett visst datum', 'pst-solides3d': 'Rita perspektivvyer av tredimensionella kroppar', 'pst-soroban': 'Rita en soroban med PSTricks', 'pst-spectra': 'Rita kontinuerliga spektrum, emissions- och absorptionsspektrum med PSTricks', 'pst-spectrum': 'Visa ett färgspektrum för olika färgmodeller', 'pst-sphericaltrochoid': 'Skapa animationer av en sfärisk trokoid', 'pst-spinner': 'Rita en fidget spinner', 'pst-stru': 'Anläggningstekniska diagram med PSTricks', 'pst-support': 'Diverse stödfiler för användning med PSTricks', 'pst-text': 'Hantera text och tecken i PSTricks', 'pst-thick': 'Rita mycket tjocka linjer och kurvor', 'pst-titration': 'Titreringskurvor för syror och baser med PSTricks', 'pst-tools': 'Stödfunktioner för PSTricks', 'pst-tree': 'Träd med PSTricks', 'pst-turtle': 'Kommandon för ”sköldpaddsoperationer”', 'pst-tvz': 'Rita träd med fler än en rot i PSTricks', 'pst-uml': 'UML-diagram med PSTricks', 'pst-vectorian': 'Sätt ornament', 'pst-vehicle': 'PSTricks-paket för fordon som rullar på grafer av matematiska funktioner', 'pst-venn': 'PSTricks-paket för att rita Venndiagram', 'pst-vowel': 'Visa diftonger med pilar i vokaldiagram', 'pst2pdf': 'Skript för att kompilera PSTricks-dokument via pdfTeX', 'pstricks': 'PostScript-makron för TeX', 'pstricks-add': 'En samling tillägg och felrättningar för pstricks', 'pstricks_calcnotes': 'Användning av PSTricks i föreläsningsanteckningar om kalkyl', 'uml': 'UML-diagram i LaTeX', 'vaucanson-g': 'PSTricks-makron för att rita automater', 'vocaltract': 'Visualisera talapparaten med LaTeX och PSTricks'}

with __import__('sqlite3').connect(__import__('pathlib').Path('.ddtp-offline-review/queue.sqlite3').resolve().as_uri() + '?mode=ro', uri=True) as db:
 row=db.execute('SELECT item FROM jobs WHERE package=? AND source=? LIMIT 1', ('texlive-pstricks', EXPECTED_SOURCE['texlive-pstricks'])).fetchone()
 if not row:
  raise ValueError('Pinned source not found')
 source=json.loads(row[0])['original_long']
 parts=__import__('re').split(r'\n[ \t]*\.[ \t]*\n',source)[2:]
 names=[p.split(' --',1)[0].strip() for p in parts]
 if len(names)!=len(ENTRIES) or set(names)!=set(ENTRIES):
  raise ValueError('CTAN entry mismatch')
 paragraphs=['PSTricks-kärnan och alla tilläggspaket.', 'Detta paket innehåller följande CTAN-paket:']
 paragraphs.extend(name+' --'+(' '+ENTRIES[name] if ENTRIES[name] else '') for name in names)
 TEXT={'texlive-pstricks': ('TeX Live: PSTricks', paragraphs)}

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
