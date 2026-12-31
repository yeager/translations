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
EXPECTED_SOURCE = {'uim-data': '0ee33fe36a023bcd279a9bf8d6bece674ca435d0e2abdac8a0c4d6f2027a215d', 'libdecor-0-dev': '5f1392d7a7850c6238bd3b2f29b2860713112e783027537de32f9d37eac1243e', 'biber': 'e00043b7a795c2793fe8d36b1ae2709c40944cb12b16f537858cb0159b5b7f95', 'libdatetime-format-iso8601-perl': '4e3d387e8583b74806be52f9d31bf1cebb2b2962d00ac87e433567fdcd388e40', 'php8.6-yaml': '45728855c071081484cc36dc37b263a95974e26e6ce41541bc581ae0e2482056', 'clang-format-21': 'a91594f07279efe338c2c68784e45cb3ad72890913897edbe4942b2f67d428e9', 'igt-gpu-tools': '71424b3170a841e57ba9fa4cde57b72390b41232a538b65d0649eaf7361a70e9'}  # gitleaks:allow (public source SHA-256 hashes)
TEXT = {'uim-data': ['Universell inmatningsmetod – datafiler', ['Uim är ett bibliotek med moduler för inmatningsmetoder som stöder olika skriftsystem och kan fungera som gränssnitt för en rad inmatningsmetoder, däribland Anthy, Canna och SKK för japanska, Pinyin för kinesiska, Byeoru för koreanska och M17n för många andra språk. De flesta funktionerna är implementerade i Scheme, vilket gör det mycket enkelt och flexibelt.', 'Detta paket innehåller datafilerna för uim.']], 'libdecor-0-dev': ['Bibliotek för fönsterdekoration på klientsidan – utvecklingsfiler', ['libdecor är ett bibliotek som kan hjälpa Wayland-klienter att rita sina fönsterdekorationer. Målet är att tillhandahålla flera bakändar som ritar dekorationerna.', 'Detta paket innehåller utvecklingsfiler.']], 'biber': ['Kraftigt utökad ersättare för BibTeX för BibLaTeX-användare', ['Paketet biblatex av Philipp Lehman håller på att bli det självklara verktyget för hantering av källhänvisningar för LaTeX-användare. Biblatex har förlitat sig på det anrika programmet BibTeX enbart för att sortera och generera en mycket generell .bbl-fil utan formateringsinstruktioner. Allt annat sköts av biblatex, som tillhandahåller ett kraftfullt och flexibelt makrogränssnitt för dem som skriver citeringsstilar.', 'Biber erbjuder en stor övermängd av BibTeX-funktionerna för BibLaTeX-användare. Dessutom erbjuder det fullständigt UTF-8-stöd (Unicode 6.0), helt anpassningsbar sortering, utdata till GraphViz för att visualisera komplexa korsreferenser, stöd för fjärrdatakällor, strukturell validering av data mot den (anpassningsbara) datamodellen och mycket mer.']], 'libdatetime-format-iso8601-perl': ['Modul för att tolka ISO 8601-format för datum och tid', ['DateTime::Format::ISO8601 är ett Perl-tillägg till DateTime som tolkar nästan alla ISO 8601-format för datum och tid. Det utmärkande draget för ISO 8601-representationer av datum och tid är att värdena ordnas från det mest till det minst signifikanta, eller enkelt uttryckt från det största (året) till det minsta (sekunden).', 'Exempel på datum: 2008-04-18\nExempel på separat datum och tid i UTC: 2008-04-18 08:47Z\nExempel på kombinerat datum och tid i UTC: 2008-04-18T08:47Z\nExempel på datum med veckonummer: 2008-W16-5', 'ISO 8601-tidsintervall kommer att stödjas i en senare version.']], 'php8.6-yaml': ['YAML 1.1-tolk och -generator för PHP', ["PHP-tillägg som ger stöd för serialisering med YAML 1.1 (YAML Ain't Markup Language) via biblioteket LibYAML."]], 'clang-format-21': ['Verktyg för formatering av C/C++/Obj-C-kod', ['Clang-format är både ett bibliotek och ett fristående verktyg med målet att automatiskt formatera om C++-källfiler enligt konfigurerbara stilguider. För detta använder clang-format Clangs lexikalanalysator för att omvandla en indatafil till en ström av token och ändrar sedan alla blanktecken runt dessa token. Målet är att clang-format ska fungera både som ett användarverktyg (helst med kraftfull IDE-integrering) och som en del av andra refaktoreringsverktyg, exempelvis för att formatera om alla rader som ändrats vid ett namnbyte.', 'Detta paket tillhandahåller också insticksmoduler för vim och emacs.']], 'igt-gpu-tools': ['IGT GPU Tools (verktyg)', ['IGT GPU Tools är en samling verktyg för utveckling och testning av DRM-drivrutinerna. Det finns många testsviter på makronivå som används mot drivrutinerna, däribland xtest, rendercheck, piglit och oglconform, men fel i dessa kan vara svåra att spåra till ändringar i kärnan, och många kräver komplicerade byggprocedurer eller särskilda testmiljöer för att ge användbara resultat. Därför innehåller IGT GPU Tools lågnivåverktyg och tester särskilt för utveckling och testning av DRM-drivrutinerna.', 'Detta paket tillhandahåller olika verktyg från IGT GPU Tools.']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check','qa_pending') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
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
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
