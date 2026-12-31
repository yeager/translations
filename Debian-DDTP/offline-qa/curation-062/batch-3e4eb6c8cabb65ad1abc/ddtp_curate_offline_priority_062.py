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

ENTRIES = {
'amsfonts': 'TeX-typsnitt från American Mathematical Society',
'bibtex': 'Bearbeta bibliografier (bib-filer) för LaTeX eller andra format',
'cm': 'Computer Modern-typsnitt',
'colorprofiles': 'Samling fria ICC-profiler',
'dvipdfmx': 'En utökad version av dvipdfm',
'dvips': 'Drivrutin för konvertering från DVI till PostScript',
'ec': 'Computer Modern-typsnitt i T1- och TS1-kodningarna',
'enctex': 'Ett TeX-tillägg som översätter indata på väg in i TeX',
'etex': 'En utökad version av TeX från NTS-projektet',
'etex-pkg': 'Stödpaket för E-TeX',
'extractbb': 'En ny implementation av extractbb, skriven i Lua',
'glyphlist': 'Adobe Glyph List och TeX-tillägg',
'graphics-def': 'Alternativfiler för färg och grafik',
'hyph-utf8': 'Avstavningsmönster uttryckta i UTF-8',
'hyphen-base': 'Grundläggande stöd för avstavning',
'hyphenex': 'Fil med avstavningsundantag för amerikansk engelska',
'ifplatform': 'Villkor för att testa vilken plattform som används',
'iftex': 'Kör jag under pdfTeX, XeTeX eller LuaTeX?',
'knuth-lib': 'Knuths källkoder för TeX och Metafont',
'knuth-local': 'Knuths lokala information',
'kpathsea': 'Bibliotek för sökning efter sökvägar till TeX-relaterade filer',
'lua-alt-getopt': 'Bearbeta programargument på samma sätt som getopt_long',
'luahbtex': 'LuaTeX med HarfBuzz-biblioteket för glyfformning',
'luatex': 'LuaTeX-motorn',
'makeindex': 'Utvecklingskällor för Makeindex',
'metafont': 'System för att beskriva typsnitt',
'mflogo': 'LaTeX-stöd för Metafonts logotypsnitt',
'mfware': 'Stödverktyg för Metafont: gftodvi, gftopk, gftype, mft',
'modes': "Samling av Metafonts mode_def-definitioner",
'pdftex': 'Ett TeX-tillägg för direkt skapande av PDF',
'plain': 'Formatet Plain TeX',
'tex': 'En avancerad sättningsmotor',
'tex-ini-files': 'Filer för att skapa TeX-format',
'texlive-common': 'Dokumentation för TeX Live (gemensamma delar)',
'texlive-en': 'TeX Live-manualen (engelska)',
'texlive-msg-translations': 'Översättningar av installationsprogrammet för TeX Live och TeX Live Manager',
'texlive-scripts': 'Infrastrukturskript för TeX Live',
'texlive.infra': 'Grundläggande infrastruktur för TeX Live',
'unicode-data': 'Unicode-data och inläsare för TeX',
'xdvi': 'DVI-förhandsgranskare för X Window System',
'texdoc': 'Åtkomst till dokumentation för TeX Live',
'texdoctk': 'Enkel åtkomst till paketdokumentation',
}

EXPECTED_SOURCE = {'texlive-base': '2cbc1901c851b1655eba49fe4be27e37b141abcac71cee31f81d0a435e496718'}
TEXT = {}
with __import__('sqlite3').connect(__import__('pathlib').Path('.ddtp-offline-review/queue.sqlite3').resolve().as_uri() + '?mode=ro', uri=True) as db:
    raw = db.execute('SELECT item FROM jobs WHERE package=? AND source=? LIMIT 1', ('texlive-base', EXPECTED_SOURCE['texlive-base'])).fetchone()
    if not raw:
        raise ValueError('Pinned source not found')
    source = json.loads(raw[0])['original_long']
    parts = __import__('re').split(r'\n[ \t]*\.[ \t]*\n', source)[2:]
    names = [p.split(' -- ', 1)[0].strip() for p in parts]
    if len(names) != len(ENTRIES) or set(names) != set(ENTRIES):
        raise ValueError('CTAN entry mismatch')
    paragraphs = ['Dessa filer betraktas som grundläggande för alla TeX-system och omfattar makron för plain TeX, Computer Modern-typsnitt och konfiguration för vanliga drivrutiner. LaTeX ingår inte.',
                  'Detta paket innehåller följande CTAN-paket:']
    paragraphs.extend(name + ' -- ' + ENTRIES[name] for name in names)
    TEXT = {'texlive-base': ('TeX Live: grundläggande program och filer', paragraphs)}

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
