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
EXPECTED_SOURCE = {'texlive-lang-german': '2b6ca7a11ef06a3b0be129a4d0d687e651ce5b3ebc129c05d553ca7685609306'}  # gitleaks:allow - public source SHA256
TEXT = {'texlive-lang-german': ['TeX Live: tyska', ['Stöd för tyska.', 'Detta paket innehåller följande CTAN-paket:', 'apalike-german – Kopia av apalike.bst med tysk lokalisering', 'autotype – LuaLaTeX-paket för automatisk språkspecifik typografi', 'babel-german – Babel-stöd för dokument skrivna på tyska', 'bibleref-german – Tysk anpassning av bibleref', 'booktabs-de – Tysk version av booktabs', 'csquotes-de – Tysk översättning av dokumentationen för csquotes', 'dehyph – Tyska avstavningsmönster för traditionell stavning', 'dehyph-exptl – Experimentella avstavningsmönster för tyska', 'dhua – Tyska förkortningar med smalt mellanrum', 'dtk-bibliography – Bibliografi för Die TeXnische Komödie', 'etdipa – Enkel och lättviktig mall för vetenskapliga dokument', 'etoolbox-de – Tysk översättning av dokumentationen för etoolbox', 'fifinddo-info – Tysk HTML-beamerpresentation om nicetext och morehype', 'fragoli – Makron för att konstruera komplexa semantiska härledningar', 'german – Stöd för tysk typografi', 'germbib – Tyska varianter av standardstilarna för BibTeX', 'germkorr – Ändra kerningen för tyska citationstecken', 'hausarbeit-jura – Klass för att skriva juridiska hemarbeten vid tyska universitet', 'hyphen-german – Tyska avstavningsmönster.', 'koma-script-examples – Exempel från KOMA-Script-boken', 'l2picfaq – Så gör man bilder i LaTeX (tyska)', 'l2tabu – Föråldrade paket och kommandon', 'latexcheat-de – En lathund för LaTeX på tyska', 'lshort-german – Tysk version av ”A Short Introduction to LaTeX2e”: LaTeX2e-Kurzbeschreibung', 'lualatex-doc-de – Handledning i LuaLaTeX (tysk översättning)', 'microtype-de – Översättning av dokumentationen för microtype till tyska', 'milog – En LaTeX-klass för att uppfylla dokumentationskraven enligt den tyska minimilönelagen MiLoG', 'quran-de – Tyska översättningar för paketet quran', 'r_und_s – Farokoder för kemikalier', 'schulmathematik – Kommandon och dokumentklasser för tyskspråkiga lärare i matematik och fysik', 'templates-fenn – Mallar för användning av TeX', 'templates-sommer – Mallar för användning av TeX', 'termcal-de – Tysk lokalisering av termcal', 'texlive-de – TeX Live-handboken (tyska)', 'tipa-de – Tysk översättning av dokumentationen för tipa', 'translation-arsclassica-de – Tysk version av arsclassica', 'translation-biblatex-de – Tysk översättning av användarhandboken för BibLaTeX', 'translation-chemsym-de – Tysk version av chemsym', 'translation-ecv-de – Dokumentation för Ecv på tyska', 'translation-enumitem-de – Dokumentation för Enumitem på tyska', 'translation-europecv-de – Tysk version av europecv', 'translation-filecontents-de – Tysk version av filecontents', 'translation-moreverb-de – Tysk version av moreverb', 'udesoftec – Avhandlingsklass för universitetet i Duisburg-Essen', 'uhrzeit – Utskrift av klockslag på tyska', 'umlaute – Tyska inmatningskodningar i LaTeX', 'voss-mathcol – Sättning av matematik i färg i (La)TeX']]}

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
