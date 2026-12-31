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
EXPECTED_SOURCE = {'texlive-lang-other': '4c7c7d66e1524b79c7a2df73d6d6f6c2e6f4e1d76faf1078b962e99da94680f8'}  # gitleaks:allow - public source SHA256
TEXT = {'texlive-lang-other': ['TeX Live: övriga språk', ['Stöd för språk som inte listas separat, däribland indiska språk, thailändska, vietnamesiska, hebreiska, indonesiska, afrikanska språk och många fler. Uppdelningen görs enbart utifrån stödets omfattning för att hålla både samlingarnas storlek och antalet samlingar rimliga.', 'Detta paket innehåller följande CTAN-paket:', 'aalok – LaTeX-klassfil för den marathispråkiga tidskriften ”Aalok”', 'akshar – Stöd för stavelser i devanagariskriften', 'amsldoc-vn – Vietnamesisk översättning av AMSLaTeX-dokumentationen', 'aramaic-serto – Typsnitt och LaTeX för syriska skriven med Serto', 'babel-azerbaijani – Stöd för azerbajdzjanska i babel', 'babel-esperanto – Babel-stöd för esperanto', 'babel-georgian – Babel-stöd för georgiska', 'babel-hebrew – Babel-stöd för hebreiska', 'babel-indonesian – Stöd för indonesiska i babel', 'babel-interlingua – Babel-stöd för interlingua', 'babel-malagasy – Malagassiska benämningar för språksystemet babel', 'babel-malay – Stöd för malajiska i babel', 'babel-sorbian – Babel-stöd för övre och nedre sorbiska', 'babel-thai – Stöd för thailändska i babel', 'babel-vietnamese – Babel-stöd för sättning av vietnamesiska', 'bangla – Ett omfattande LaTeX-paket för bengali', 'bangtex – Skriv bengali och assamesiska med LaTeX', 'bengali – Stöd för språket bengali', 'bookbangla – Skriv böcker på bengali och assamesiska med memoir', 'burmese – Grundläggande stöd för att skriva burmesiska', 'chhaya – Språkvetenskapliga glosseringar på marathi', 'cjhebrew – Sätt hebreiska med LaTeX', 'ctib – Tibetanska för TeX och LaTeX2e', 'culmus – Hebreiska typsnitt från Culmus-projektet', 'ethiop – LaTeX-makron och typsnitt för sättning av amhariska', 'ethiop-t1 – Typ 1-versioner av amhariska typsnitt', 'fc – Typsnitt för afrikanska språk', 'fonts-arundina – DejaVu-kompatibla thailändska typsnitt', 'fonts-tlwg – Thailändska typsnitt för LaTeX från TLWG', 'hebrew-fonts – Inmatningskodningar, typsnittskodningar och typsnittsdefinitionsfiler för hebreiska', 'hindawi-latex-template – LaTeX-mall för författare till Hindawis tidskrifter', 'hyphen-afrikaans – Afrikanska avstavningsmönster.', 'hyphen-armenian – Armeniska avstavningsmönster.', 'hyphen-coptic – Koptiska avstavningsmönster.', 'hyphen-esperanto – Esperantos avstavningsmönster.', 'hyphen-ethiopic – Avstavningsmönster för etiopiska skrifter.', 'hyphen-georgian – Georgiska avstavningsmönster.', 'hyphen-hebrew – Hebreiska avstavningsmönster.', 'hyphen-indic – Avstavningsmönster för indiska språk.', 'hyphen-indonesian – Indonesiska avstavningsmönster.', 'hyphen-interlingua – Interlinguas avstavningsmönster.', 'hyphen-sanskrit – Sanskrits avstavningsmönster.', 'hyphen-thai – Thailändska avstavningsmönster.', 'hyphen-turkmen – Turkmenska avstavningsmönster.', 'hyphen-vietnamese – Vietnamesiska avstavningsmönster.', 'latex-mr – Praktisk guide till LaTeX och Polyglossia för marathi och andra indiska språk', 'latexbangla – Skriv bengali och assamesiska med vanlig LaTeX', 'latino-sine-flexione – LaTeX-stöd för dokument skrivna på Peanos interlingua', 'lshort-thai – Introduktion till LaTeX på thailändska', 'lshort-vietnamese – Vietnamesisk version av LaTeX-introduktionen', 'malagasy-numberwords – Räkneord, ordningstal och ord för decimaler, procent, valutor och datum på malagassiska', 'marathi – Sätt marathi med XeLaTeX eller LuaLaTeX', 'ntheorem-vn – Vietnamesisk översättning av dokumentationen för ntheorem', 'quran-bn – Bengaliska översättningar för paketet quran', 'quran-id – Indonesiskt översättningstillägg för paketet quran', 'quran-ur – Urduspråkiga översättningar för paketet quran', 'sanskrit – Sanskritstöd', 'sanskrit-t1 – Typ 1-version av typsnitten ”skt” för sanskrit', 'thaienum – Thailändska beteckningar i enumerate-miljöer', 'thaispec – Thailändsk textsättning i XeLaTeX', 'tuzuk – Dokumentklass för turkiska stadgar och förordningar', 'unicode-alphabets – Makron för att använda tecken från Unicodes privata användningsområde', 'velthuis – Sätt devanagari', 'vntex – Stöd för vietnamesiska', 'wnri – Ridgeways typsnitt', 'wnri-latex – LaTeX-stöd för wnri-typsnitt']]}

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
