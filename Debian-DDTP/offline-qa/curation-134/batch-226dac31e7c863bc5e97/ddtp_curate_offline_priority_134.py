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
EXPECTED_SOURCE = {'gir1.2-rest-1.0': 'c252c13d2cc3286a1d04f352deb7549fc7c48e1005e6f6173f432529426c7e7f', 'libreoffice-l10n-en-gb': 'b9d5223cb657c6c657c1a73c1100792868726652308982406069a33ddcbc58b8', 'libkdsingleapplication-qt6-1.0': 'bbbd02bb064bb5497c5ab70a2fb2ac3875bdd7dac3f27410459da98051872480', 'libxcb-xrm0': 'e5e45763b7cf8c768026d185dc93f92e0411e689fe09620337c7218b0b4f9fc5', 'printer-driver-dymo': '620a9d188c830018168cb07eb25886c887128591031637b2c9fc66e3a7081f1a', 'lintian': 'f9eb25156ffdf058acdebe1141e54c0d054b5c4d66a8f057bc3c616f7ad959b7', 'foomatic-db-compressed-ppds': '2aea059259a2b7cab55cf1d27e76c44d338b97df34d15f44d41b834e250987b8', 'libjs-popper.js': '94be60e2bdaa1712307d98ec0e80c61e0e6472fd546b4763a6efaac5361b54e8', 'libplayerctl2': '3957cb81f4cce61539d40572ccfb97cb41ad9cd8b1df032aaa90501aab3c847c', 'qml6-module-org-kde-milou': 'a6400c7b4306765eb14a354e14eed4940ca834e0f882a2324553511945c16be6', 'libtext-markdown-discount-perl': '23bf72dd02d8b6d0fd853d9cdb79b5b3ffe074131343c0a9036eea5b94b9397d'}  # gitleaks:allow - public source SHA256
TEXT = {'gir1.2-rest-1.0': ['bibliotek för åtkomst till REST-tjänster (introspektionsfiler)', ['Detta bibliotek utformades för att underlätta åtkomst till webbtjänster som uppger sig vara ”RESTful”. Det innehåller omslagsfunktioner för libsoup och libxml för att underlätta fjärranvändning av RESTful-API:et.', 'Detta paket innehåller introspektionsdata.', 'De kan användas av paket som använder GIRepository-formatet för att generera dynamiska bindningar.']], 'libreoffice-l10n-en-gb': ['kontorssvit – språkpaket för brittisk engelska', ['LibreOffice är en komplett kontorssvit som nästan direkt kan ersätta Microsoft(R) Office.', 'Detta paket innehåller lokaliseringen av LibreOffice till brittisk engelska. Det innehåller användargränssnittet, mallarna och funktionerna för automatisk text. Observera att inte allt är tillgängligt för alla tänkbara språk. Du kan byta språk för användargränssnittet via lokalinställningssystemet.', 'Stavningsordböcker, avstavningsmönster, synonymordböcker och hjälp ingår inte i detta paket. Sådana finns i separata paket (myspell-*, hyphen-*, mythes-*, libreoffice-help-*).', 'Om du bara vill kunna stavningskontrollera med mera på andra språk kan du installera extra ordböcker, avstavningsmönster och synonymordböcker oberoende av språkpaketen.']], 'libkdsingleapplication-qt6-1.0': ['KDAB:s hjälpklass för program med en enda instans (bibliotek)', ['KDSingleApplication tillhandahåller en hjälpklass för att säkerställa att ett program bara har en instans, det vill säga inte kan startas mer än en gång för en användare.', 'Detta paket tillhandahåller Qt-hjälpklassen som bibliotek.']], 'libxcb-xrm0': ['hjälpfunktioner för X resursmanager', ['Detta paket innehåller biblioteksfiler som behövs för att köra program som använder libxcb-xrm, som tillhandahåller hjälpfunktioner för X resursmanager.', 'Modulen xcb-util tillhandahåller ett antal bibliotek som bygger på libxcb, kärnan i X-protokollet, och några av dess tillägg. Dessa experimentella bibliotek tillhandahåller praktiska funktioner och gränssnitt som gör det råa X-protokollet mer användbart. Vissa bibliotek tillhandahåller också klientkod som inte strikt ingår i X-protokollet men som traditionellt har tillhandahållits av Xlib.']], 'printer-driver-dymo': ['skrivardrivrutin för DYMO', ['CUPS-filterdrivrutin för olika DYMO-etikettskrivare. LabelManager 400, 450, PC, PC II och PnP, LabelPoint 350 samt LabelWriter 300, 310, 315, 320, 330, 330 Turbo, 400, 400 Turbo, 450, 450 DUO Label, 450 DUO Tape, 450 Turbo, 450 Twin Turbo, 4XL, DUO Label, DUO Tape, DUO Tape 128, SE450 och Twin Turbo.', 'Detta paket innehåller CUPS-filterdrivrutinen och komprimerade PPD-filer för de skrivare som stöds.']], 'lintian': ['verktyg för kontroll av Debian-paket', ['Lintian granskar Debian-paket och rapporterar fel och brott mot policyn. Det innehåller automatiserade kontroller för många aspekter av Debians policy och även vissa kontroller för vanliga fel.', 'Verktyget är användbart för alla som vill kontrollera att Debian-paket följer Debians policy. Varje Debian-paketansvarig bör kontrollera paket med detta verktyg innan de laddas upp till arkivet.']], 'foomatic-db-compressed-ppds': ['stöd för skrivare från OpenPrinting – komprimerade PPD-filer från databasen', ['Foomatic är ett utskriftssystem som gör det enklare att konfigurera vanliga skrivare för användning med Debian och andra operativsystem. Det fungerar som länken mellan en utskriftsköhanterare som CUPS eller lpr och den faktiska skrivaren genom att tala om för datorn hur filer som skickas till skrivaren ska bearbetas.', 'Detta paket innehåller alla PPD-filer som kan genereras från Foomatic-databasen i ett litet komprimerat arkiv. Det minskar diskutrymmet som behövs avsevärt jämfört med Foomatics XML-databas och gör dessutom listning av alla tillgängliga PPD-filer och extrahering av önskad PPD mycket snabbare än med XML-databasen.']], 'libjs-popper.js': ['JavaScript-bibliotek för placering av popup-element', ['Ett popup-element är ett element på skärmen som ”poppar ut” ur programmets naturliga flöde. Vanliga exempel är verktygstips, popup-rutor och rullgardinsmenyer.']], 'libplayerctl2': ['verktyg för att styra mediespelare via MPRIS (bibliotek)', ['Playerctl är ett kommandoradsverktyg och bibliotek för att styra mediespelare som implementerar specifikationen MPRIS D-Bus Interface. Spelare som stöds är audacious, cmus, mopidy, mpd, mpv, quod libet, rhythmbox, spotify och vlc.', 'Playerctl gör det enkelt att binda spelaråtgärder som uppspelning och paus till medietangenter. Det tillhandahåller också ett bibliotek som kan introspekteras och nås från många populära skriptspråk och ger mer detaljerad kontroll, till exempel möjlighet att prenumerera på händelser från mediespelare eller hämta metadata som artist och titel för det spår som spelas.', 'Detta paket innehåller det delade biblioteket.']], 'qml6-module-org-kde-milou': ['plasmoid särskilt för sökning', ['Milou kan också användas som ett alternativ till KRunner och kan starta program. Den främsta skillnaden är att det är mer inriktat på sökning.']], 'libtext-markdown-discount-perl': ['Perl-gränssnitt till Discount', ['Text::Markdown::Discount är en Perl-modul som implementerar bindningarna till discount, en implementation av John Grubers märkspråk Markdown.', 'Tack vare prestandan hos Discount bearbetar Text::Markdown::Discount text formaterad i Markdown snabbt och klarar testsviten för Markdown 1.0.']]}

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
