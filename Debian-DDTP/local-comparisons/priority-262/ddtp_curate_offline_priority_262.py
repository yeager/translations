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
EXPECTED_SOURCE = {'python3-bcj': '7c1df80c012d63ecc890360083b2224248acb95f8146a0fb9f987aa4c2655004', 'fonts-wqy-microhei': '25c0d0666f1a4895e0a2735863e249dc1b65e2cab2dd8fa800305ce622ae9836', 'alsa-firmware-loaders': '87935477e4cdfc0b11304fbfb3eb693e0f0c30d8697f310b830d6804ac566335', 'gddrescue': '1f8f81747d0e38b69482ae0ecaff8a101a908e807272d52a5411e4afbecd251e'}  # gitleaks:allow (public source SHA-256 hashes)
TEXT = {'python3-bcj': ['BCJ-filter (Branch-Call-Jump) för Python', ['Inom datakomprimering syftar BCJ, en förkortning av Branch-Call-Jump, på en teknik som förbättrar komprimeringen av maskinkod i körbara binärfiler genom att ersätta relativa grenadresser med absoluta. Det gör att en LZMA-komprimerare kan identifiera duplicerade mål och uppnå en högre komprimeringsgrad.', 'BCJ används som standardfilter för körbara binärfiler i komprimeringsverktyget 7-zip.', 'pybcj tillhandahåller Python-bindningar till en BCJ-implementation i C. C-koden härrör från p7zip, en portabel implementation av 7-zip. pybcj stöder Intel/AMD x86/x86_64, Arm/Arm64, ArmThumb, Sparc, PPC och IA64.']], 'fonts-wqy-microhei': ['Sans serif-typsnitt för CJK härlett från Droid', ['Typsnittsfamiljen WenQuanYi Micro Hei är ett högkvalitativt konturtypsnitt för CJK i sans serif-stil, även kallad Hei, Gothic eller Dotum bland kinesiska, japanska respektive koreanska användare. Det härleddes från ”Droid Sans Fallback”, ”Droid Sans” och ”Droid Sans Mono”, som gavs ut av Google Corp. Detta typsnittspaket innehåller två snitt, ”Micro Hei” och ”Micro Hei Mono”, i en TrueType Collection-fil (ttc). Alla enhetliga CJK-han-glyfer, det vill säga GBK Hanzi, i intervallet U+4E00–U+9FC3 enligt Unicode Standard 5.1 täcks, med ytterligare stöd för många andra internationella skriftsystem såsom latin, utökat latin, hangul och kana. Typsnittsfilen är mycket kompakt (cirka 5 MB) jämfört med de flesta kända CJK-typsnitt. Därför kan det användas på handhållna enheter eller inbyggda system, eller på PC med ett mycket litet minnesavtryck. Eftersom båda snitten innehåller instruktioner för hintning och kerning av latinska glyfer är de utmärkta som skrivbordstypsnitt.']], 'alsa-firmware-loaders': ['ALSA-program för inläsning av programvara till särskild maskinvara', ['En samling program för inläsning av programvara till särskild maskinvara:', 'cspctl – kontrollprogram för Sound Blaster 16 ASP/CSP\n hdsploader – fast programvaruinläsare för RME Hammerfall DSP-kort\n mixartloader – fast programvaruinläsare för Digigram miXart-drivrutiner\n pcxhrloader – fast programvaruinläsare för Digigram pcxhr-kompatibla ljudkort\n sscape_ctl – kontrollverktyg och fast programvaruinläsare för SoundScape\n usx2yloader – fast programvaruinläsare för Tascam USX2Y USB-ljudkort\n vxloader – fast programvaruinläsare för Digigram VX-ljudkort']], 'gddrescue': ['GNU:s verktyg för dataåterställning', ['Verktyget gddrescue kopierar data från en fil eller blockenhet (hårddisk, cd-rom med mera) till en annan och försöker så långt som möjligt rädda data vid läsfel.', 'gddrescue trunkerar inte utdatafilen om det inte uttryckligen begärs. Varje gång du kör det på samma utdatafil försöker det därför fylla i luckorna.', 'Den grundläggande driften av gddrescue är helt automatisk. Du behöver alltså inte vänta på ett fel, stoppa programmet, läsa loggen, köra det baklänges och så vidare. Om du använder funktionen för loggfil i gddrescue återställs data mycket effektivt eftersom bara de block som behövs läses. Du kan också avbryta återställningen när som helst och senare återuppta den från samma punkt.', 'Automatisk sammanslagning av säkerhetskopior. Om du har två eller fler skadade kopior av en fil, cd-rom eller liknande och kör gddrescue på dem alla, en i taget, med samma utdatafil, får du troligen en fullständig och felfri fil. Det beror på att sannolikheten för att skadade områden finns på samma ställen i de olika indatafilerna är mycket liten. Med loggfilen läses bara de block som behövs från den andra och följande kopior.', 'Loggfilen sparas regelbundet på disk. Vid en krasch kan du därför återuppta återställningen med mycket lite omkopiering. Samma loggfil kan också användas för flera kommandon som kopierar olika delar av filen och för flera återställningsförsök över olika delmängder.', 'gddrescue justerar sin in- och utmatningsbuffert efter sektorstorleken så att den kan användas för läsning från råa enheter. Av effektivitetsskäl justeras den också efter minnets sidstorlek om sidstorleken är en multipel av sektorstorleken.', 'Observera att detta är GNU-versionen av ddrescue, som tillhandahåller den körbara filen ddrescue. Paketet heter gddrescue eftersom Kurt Garloffs version av ddrescue redan använde paketnamnet ddrescue.']]}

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
