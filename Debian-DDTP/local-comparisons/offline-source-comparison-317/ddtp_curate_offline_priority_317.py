#!/usr/bin/env python3
"""Correct five source-compared drafts, then run all local QA tools."""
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
EXPECTED_SOURCE = {'atril-common': '8ebb88654d01bc301d297435cef75fa1646e01bf15e0cfc5a397b266d953b44d', 'kate-data': '9ef94b171148a6c03f83c4b007154b10944341ed6a1e04aeeafcb94ebecbc41f', 'gir1.2-gtksource-4': 'c7108afcf0fff19165366381a353c06483b42b1c7a0bdcf052be65bdb380e9b4', 'mate-power-manager-common': '3a55a2f933501eeb4c163814febe5844c834c20063aa7975a660d3655a367d64', 'mate-media': '4f60bfca4993696fde42995a4e388278ae240d48319b224fbdf94841626a14b1', 'mate-notification-daemon': '6666989d2b133d4fe8d69f62896c6c5320bcc84501eca23adc7033509ac11fba', 'mate-notification-daemon-common': 'd832e4968c9e0bcf02c2856a101086e5fcee91e93cccb9ecd6401a3c52f1a872', 'libgedit-gfls-common': 'ff2c8eb88894600923300f919949d1704ded862598390a2f1950e176e0747398', 'python3-vobject': '5d0581bf0efd9ae9b729b8d2b5550fb69bf5941a3ac9f92b85c5c157617e4c16'}
TEXT = {'atril-common': ['Dokumentvisaren Atril för MATE (gemensamma filer)', ['Atril är en enkel dokumentvisare för flersidiga dokument. Den kan visa och skriva ut filer i formaten PostScript (PS), Encapsulated PostScript (EPS), DJVU, DVI, EPUB, ComicBook och Portable Document Format (PDF).', 'Detta paket innehåller de arkitekturoberoende filerna.']], 'kate-data': ['Gemensamma datafiler för textredigeraren Kate', ['Detta paket innehåller de arkitekturoberoende gemensamma datafiler som behövs för textredigeraren Kate.']], 'gir1.2-gtksource-4': ['GIR-filer för GTK+-komponenten för syntaxmarkering', ['GtkSourceView är en textkomponent som utökar standardkomponenten GtkTextView i GTK+ 3.x. Den förbättrar GtkTextView med syntaxmarkering och andra funktioner som är typiska för en källkodsredigerare.', 'Detta paket innehåller information för GObject-introspektion.']], 'mate-power-manager-common': ['Energihanteringsverktyg för MATE-skrivbordet (gemensamma filer)', ['MATE Power Manager är en sessionstjänst för MATE-skrivbordet som hanterar system- eller skrivbordshändelser relaterade till strömförsörjning och utlöser motsvarande åtgärder. Grundtanken är att helt dölja dessa komplexa uppgifter och bara visa några inställningar som är viktiga för användaren.', 'MATE Power Manager visar och hanterar batteristatus, händelser när strömkontakten ansluts eller kopplas ur, skärmens ljusstyrka och strömsparande för processor, grafikkort och hårddisk. Det kan aktivera vänteläge till RAM, viloläge eller avstängning och är integrerat med andra delar av MATE-skrivbordet.', 'Detta paket innehåller de arkitekturoberoende filerna.']], 'mate-media': ['Medieverktyg för MATE', ['MATE:s medieverktyg består av ljudmixern och panelprogrammet för volymkontroll.', 'Detta paket använder biblioteket libmatemixer som stöder ALSA och PulseAudio som ljudbakändar.']], 'mate-notification-daemon': ['Demon som visar passiva popup-aviseringar', ['mate-notification-daemon visar passiva popup-aviseringar enligt Desktop Notifications Specification.', 'Desktop Notifications Specification anger ett standardiserat sätt att visa passiva popup-aviseringar på Linux-skrivbordet. De är avsedda att informera användaren om något utan att avbryta arbetet med en dialogruta som måste stängas. Passiva popup-aviseringar kan automatiskt försvinna efter en kort tid enligt specifikationen.']], 'mate-notification-daemon-common': ['Demon som visar passiva popup-aviseringar (gemensamma filer)', ['mate-notification-daemon visar passiva popup-aviseringar enligt Desktop Notifications Specification.', 'Desktop Notifications Specification anger ett standardiserat sätt att visa passiva popup-aviseringar på Linux-skrivbordet. De är avsedda att informera användaren om något utan att avbryta arbetet med en dialogruta som måste stängas. Passiva popup-aviseringar kan automatiskt försvinna efter en kort tid enligt specifikationen.', 'Detta paket innehåller de arkitekturoberoende filerna.']], 'libgedit-gfls-common': ['Bibliotek för inläsning och lagring av filer för gedit – gemensamma filer', ['libgedit-gfls är ett bibliotek för inläsning och lagring av filer i textredigeraren gedit.', 'Detta paket innehåller arkitekturoberoende filer såsom översättningar.']], 'python3-vobject': ['Tolka iCalendar och vCards i Python 3', ['Tolkar iCalendar- och vCard-filer till Python 3-datastrukturer och avkodar relevanta kodningar. Serialiserar även vobject-datastrukturer till giltiga Unicode-strängar i iCalendar- eller vCard-format.']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared','local_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check','qa_pending') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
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
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared','local_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
