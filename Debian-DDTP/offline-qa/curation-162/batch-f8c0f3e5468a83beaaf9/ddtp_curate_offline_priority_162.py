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
EXPECTED_SOURCE = {'texlive-humanities': '1d2954b998e20f598244766d13db066b13550c4a0ef3304bb22c740382326467'}  # gitleaks:allow - public source SHA256
TEXT = {'texlive-humanities': ['TeX Live – humanistiska paket', ['Paket för juridik, lingvistik, samhällsvetenskap, humaniora med mera.', 'Detta paket innehåller följande CTAN-paket:', 'adtrees – Makron för att rita adpositionsträd', 'bibleref – Formatera bibelcitat', 'bibleref-lds – Bibelhänvisningar, inklusive hänvisningar till skrifterna från Jesu Kristi Kyrka av Sista Dagars Heliga', 'bibleref-mouth – Konsekvent formatering av bibelhänvisningar', 'bibleref-parse – Ange bibelavsnitt i ett läsbart format', 'covington – LaTeX-makron för lingvistik', 'diadia – Paket för att föra diabetesdagbok', 'dramatist – Typsätt dramer i både vers och prosa', 'dvgloss – Verktyg för att sätta interlinjärt glosserad text', 'ecltree – Träd med makrona epic och eepic', 'edfnotes – Kritiska kommentarer till fotnoter med ednotes', 'edmac – Typsätt kritiska utgåvor', 'eledform – Definiera textvarianter', 'eledmac – Typsätt vetenskapliga utgåvor', 'expex – Lingvistiska exempel och glosor med stöd för hänvisningar', 'expex-glossonly – Hjälper användare av gb4e, linguex och covington att använda ExPex glosseringsmakron', 'gb4e – Lingvistiska verktyg', 'gb4e-next – Lingvistiska verktyg', 'gmverse – Paket för typsättning av (korta) dikter', 'interlinear – Paket för att skapa interlinjärt glosserade texter med anpassningsbar formatering', 'jura – Dokumentklass för tyska juridiska texter', 'juraabbrev – Förkortningar för typsättning av (tyska) juridiska dokument', 'juramisc – Typsättning av tyska juridiska dokument', 'jurarsp – Hänvisningar till domar och officiella handlingar i (tyska) juridiska dokument', 'langnames – Namnge språk och deras genetiska släktskap konsekvent', 'ledmac – Typsätt vetenskapliga utgåvor', 'lexikon – Makron för en tvåspråkig ordbok', 'lexref – Smidiga och enhetliga hänvisningar till rättsliga bestämmelser', 'ling-macros – Makron för typsättning av formell lingvistik', 'linguex – Formatera lingvisters exempel', 'linguexx – Paket med stöd för taggning vid typsättning av lingvistiska exempel och glosor', 'linguistix – Utökat stöd för lingvistik', 'liturg – Stöd för typsättning av katolska liturgiska texter', 'liturgy-cw – Skapa dokument i stilen Common Worship', 'metrix – Typsätt metriska tecken för latinsk text', 'nnext – Utökning av paketet gb4e', 'opbible – Skapa en studiebibel med OpTeX', 'parallel – Typsätt parallella texter', 'parrun – Typsätt (två) parallella textflöden', 'phonrule – Typsätt linjära fonologiska regler', 'plari – Typsättning av teatermanus', 'play – Typsätt dramatik med LaTeX', 'poemscol – Typsättning av kritiska poesiutgåvor', 'poetry – Verktyg för typsättning av poesi och poetisk struktur', 'poetrytex – Typsätt poesiantologier', 'qobitree – LaTeX-makron för typsättning av träd', 'qtree – Rita trädstrukturer', 'reledmac – Typsätt vetenskapliga utgåvor', 'rrgtrees – Lingvistiska träddiagram för Role and Reference Grammar (RRG) med LaTeX', 'rtklage – Ett paket för tyska jurister', 'screenplay – En klassfil för att typsätta filmmanus', 'screenplay-pkg – Paketversion av dokumentklassen screenplay', 'sharedline – Typsätt delade rader i dramatisk vers', 'sides – En LaTeX-klass för typsättning av teaterpjäser', 'stage – En LaTeX-klass för teaterpjäser', 'textglos – Typsätt och indexera lingvistiska glosförkortningar', 'thalie – Typsätt dramatiska verk', 'theatre – Ett avancerat paket för typsättning av teaterpjäser', 'tree-dvips – Makron för träd och annat som lingvister använder', 'verse – Hjälpmedel för typsättning av enkel vers', 'xyling – Rita syntaktiska träd med mera för lingvistisk litteratur med xy-pic']]}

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
