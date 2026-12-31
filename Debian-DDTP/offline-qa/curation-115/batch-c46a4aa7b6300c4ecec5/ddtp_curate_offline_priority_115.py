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
EXPECTED_SOURCE = {'xmms2-plugin-id3v2': 'b0ae5647834fa43bae59a5a7777fbdbbf04b6701ee872ef7b1b6b0315f02e30b', 'xmms2-plugin-mad': 'fe46523bb1f1b582933cbc81dbb3e4f087ef7a3e427b7588e04987f7c2459a07', 'xmms2-plugin-vorbis': 'aa8d17022854759a27f0eb60e26a8d8da8ccef843472473b846117813a202172', 'xmms2-plugin-alsa': 'bb394b72687aac8b78b3150b666cdda93a61b75ae8f414d590a321c8f02af812', 'puredata-utils': '7e1fe10e96b22dcbaf668ebd3701f0cd4887319378604dc4df01b29469f13965', 'jupyter-console': 'e4533dbaf3f98a576ff6484ae2e05f0b365d0cd1c5b2f5fc599d7b8547bba38d', 'python3-docx': '7ea942d644bdf68d804feec53e438711026d12872fbb6409c29c1d16b8f19ae2', 'shntool': 'ec955d785eaffb111536aaafcbf696f36fabeba18bf23ef01004707689ef05c3'}  # gitleaks:allow - public source SHA256
TEXT = {'xmms2-plugin-id3v2': ('XMMS2 – ID3v2-insticksmodul', ['XMMS2 är en omarbetning av musikspelaren XMMS. Det använder en klient-servermodell som tillåter flera, även samtidiga, användargränssnitt i både text och grafik. Alla vanliga ljudformat stöds via insticksmoduler. Dessutom finns ett flexibelt mediebibliotek för att organisera din musik.', 'Detta paket möjliggör hantering av ID3v2-taggar.']), 'xmms2-plugin-mad': ('XMMS2 – MP3-avkodare baserad på libmad', ['XMMS2 är en omarbetning av musikspelaren XMMS. Det använder en klient-servermodell som tillåter flera, även samtidiga, användargränssnitt i både text och grafik. Alla vanliga ljudformat stöds via insticksmoduler. Dessutom finns ett flexibelt mediebibliotek för att organisera din musik.', 'Detta paket möjliggör MP3-avkodning för XMMS2 med libmad.']), 'xmms2-plugin-vorbis': ('XMMS2 – Vorbis-avkodare', ['XMMS2 är en omarbetning av musikspelaren XMMS. Det använder en klient-servermodell som tillåter flera, även samtidiga, användargränssnitt i både text och grafik. Alla vanliga ljudformat stöds via insticksmoduler. Dessutom finns ett flexibelt mediebibliotek för att organisera din musik.', 'Detta paket möjliggör Ogg Vorbis-avkodning för XMMS2.']), 'xmms2-plugin-alsa': ('XMMS2 – ALSA-utmatning', ['XMMS2 är en omarbetning av musikspelaren XMMS. Det använder en klient-servermodell som tillåter flera, även samtidiga, användargränssnitt i både text och grafik. Alla vanliga ljudformat stöds via insticksmoduler. Dessutom finns ett flexibelt mediebibliotek för att organisera din musik.', 'Detta paket möjliggör ALSA-utmatning för XMMS2.']), 'puredata-utils': ('realtidssystem för datormusik och grafik – verktygsprogram', ['Pure Data (även kallat Pd) är en grafisk programmeringsmiljö i realtid för bearbetning av ljud och grafik.', 'Detta paket tillhandahåller verktygsprogram för puredata, nämligen pdsend och pdreceive, för att skicka och ta emot FUDI över nätverket.']), 'jupyter-console': ('terminalklient för Jupyter (skript)', ['Konsolgränssnitt för Jupyter-kärnor, baserat på en terminal och liknande ipython men med stöd för kärnor som inte använder Python.', 'Detta paket installerar skriptet jupyter-console.']), 'python3-docx': ('bibliotek för att skapa och uppdatera Microsoft Word-filer (Python 3)', ['python-docx är ett Python-bibliotek för att skapa och uppdatera Microsoft Word-filer (.docx).', 'Detta paket installerar biblioteket för Python 3.']), 'shntool': ('mångsidigt verktyg för att bearbeta och analysera WAV-filer', ['shntool är ett mångsidigt verktyg för bearbetning och rapportering av WAVE-data. Filformaten är abstraherade från kärnan, så det kan bearbeta alla filer som innehåller WAVE-data, komprimerade eller ej, förutsatt att det finns en formatmodul för den aktuella filtypen.', 'shntool har inbyggt stöd för .wav-filer. Om du vill använda andra format måste motsvarande hjälpprogram vara installerade. Några av dessa hjälpprogram, särskilt för Monkey’s Audio, LPAC och OptimFROG, finns ännu inte i Debian.', 'Med de ovan nämnda hjälpprogrammen kan shntool konvertera filer mellan alla format som stöds.'])}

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
