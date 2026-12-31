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
EXPECTED_SOURCE = {'python3-oslo.concurrency': '75952431a1ba499f1e050df5b1d922425be2a5d31af48800eefab615504da760', 'gir1.2-goocanvas-2.0': '79ff533eedaa5dfcf3e4f8ac2cf23a3b5655b06783038f2e64c5a0ff96aecbb9', 'libkweathercore-data': '124d293f1b56e2c41a653eae978e46bbf8df8d7864156f7857ffb1d3fbcc8442', 'libnotify-dev': '2b4fc43cb5c6dce9f71b249d4d3950d3c2c0cc95b8ebd0200b4b5345ebcc46d7', 'repowerd': '9600669a32b4e8557e7cb6f9649594a6fe5895acae28815b470194bb28685222', 'repowerd-data': 'c206685136db390c7dd288e572b03b38da9fe85bd7381ec35fcd89e20126474b', 'supercollider-common': '4216c15eec14a27c9f36fe8494e12dd83b391f806adef1dc7949f3aa30f9d32c', 'libedataserver1.2-dev': '97b7d40653ff0512978be82a94b848be3ee598be07a5ed35478eeb06e14dbbe8', 'gambas3-gb-settings': '2ff2d4cbea3bb22879f9d25898668bb0f00933d801d78e6b27b1d9639c239805', 'gstreamer1.0-plugins-base-apps': '341fb183c51088c7fe835506f87e6a0da7127ce7b22230700647861204be3c15', 'libunibreak-dev': 'b9c9ad71b95711f8d81efba1f7293085b362970be2c7ad87d2e69f775822012f', 'maxima-emacs': '982795fdeb8885df1d8a6454c335ede47e87fc5196eb0410b28087674b7d4a5a'}  # gitleaks:allow - public source SHA256
TEXT = {'python3-oslo.concurrency': ('oslo.concurrency-bibliotek – Python 3.x', ['Biblioteket oslo.concurrency tillhandahåller lösningar för att hantera samtidighet och lås inom OpenStack-projekt.', 'Detta paket innehåller Python 3.x-modulen.']), 'gir1.2-goocanvas-2.0': ('GObject-introspektionsdata för GooCanvas – gir-bindningar', ['GooCanvas är en ritytekomponent för GTK+ som använder 2D-biblioteket Cairo för att rita. Det har en uppdelning mellan modell och vy och använder gränssnitt för rityteobjekt och vyer, så att du enkelt kan göra valfritt programobjekt till rityteobjekt.', 'Detta paket innehåller GObject-introspektionsdata.', 'De kan användas av paket som använder GIRepository-formatet för att generera dynamiska bindningar.']), 'libkweathercore-data': ('arkitekturoberoende data för KWeatherCore', ['Hämta väderprognoser och varningar enkelt var som helst på jorden. Det tillhandahåller ett högnivåbibliotek för väderrelaterade funktioner.', 'Du kan hämta vädret efter plats eller koordinat. Det går också att hämta varningar för ett land.', 'Detta paket innehåller arkitekturoberoende data för KWeatherCore.']), 'libnotify-dev': ('skickar skrivbordsaviseringar till en aviseringsdemon (utvecklingsfiler)', ['Ett bibliotek som skickar skrivbordsaviseringar till en aviseringsdemon enligt specifikationen Desktop Notifications. Aviseringarna kan användas för att informera användaren om en händelse eller visa någon form av information utan att störa användaren.', 'Detta paket innehåller inkluderingsfilerna och det statiska biblioteket.']), 'repowerd': ('strömtillståndsdemon för Lomiri', ['Denna demon övervakar och styr systemets strömtillstånd för operativmiljön Lomiri. Den tillhandahåller ett D-Bus-gränssnitt där systemtjänster kan begära ett strömtillstånd, vilket i praktiken låter tjänster blockera viloläge.', 'Detta paket innehåller själva repowerd-demonen.']), 'repowerd-data': ('data för demonen för strömtillstånd i Lomiri', ['Denna demon övervakar och styr systemets strömtillstånd för operativmiljön Lomiri. Den tillhandahåller ett D-Bus-gränssnitt där systemtjänster kan begära ett strömtillstånd, vilket i praktiken låter tjänster blockera viloläge.', 'Detta paket innehåller datafiler som behövs av repowerd.']), 'supercollider-common': ('gemensamma filer för SuperCollider', ['SuperCollider är en miljö och ett programspråk för ljudsyntes i realtid och algoritmisk komposition. Det tillhandahåller ett tolkat objektorienterat språk som fungerar som nätverksklient till en modern server för ljudsyntes i realtid.', 'Detta paket innehåller de arkitekturoberoende filerna för SuperCollider.']), 'libedataserver1.2-dev': ('verktygsbibliotek för Evolution Data Server (utvecklingsfiler)', ['Databasservern, kallad Evolution Data Server, ansvarar för att hantera kalender- och adressboksinformation.', 'Detta paket innehåller huvudfiler och det statiska biblioteket för libedataserver.']), 'gambas3-gb-settings': ('Gambas-verktyg för inställningar', ['Gambas är en fri utvecklingsmiljö baserad på en Basic-tolk med objekttillägg, liknande Visual Basic(tm) (men det är ingen klon!).', 'Detta är en komponent skriven i Gambas som tillhandahåller flera verktyg.']), 'gstreamer1.0-plugins-base-apps': ('hjälpprogram för GStreamer från grunduppsättningen', ['GStreamer är ett ramverk för strömmande medier som bygger på grafer av filter som arbetar med mediedata. Program som använder biblioteket kan göra allt från ljudbearbetning i realtid till videouppspelning och nästan allt annat med medieanknytning. Dess insticksbaserade arkitektur gör att nya datatyper eller bearbetningsmöjligheter enkelt kan läggas till genom att installera nya insticksmoduler.', 'Detta paket innehåller hjälpprogram från ”base”-uppsättningen, en grundläggande exempeluppsättning av element.']), 'libunibreak-dev': ('bibliotek för radbrytning i Unicode (utvecklingsfiler)', ['libunibreak är en implementation av Unicodes algoritm för radbrytning som beskrivs på http://www.unicode.org/reports/tr29/tr29-21.html', 'Detta paket innehåller huvudfiler för utveckling.']), 'maxima-emacs': ('datoralgebrasystem – Emacs-gränssnitt', ['Maxima är ett program för helt symboliska beräkningar. Det har fullständigt stöd för symbolisk hantering av polynom, matriser och rationella funktioner, integrering, Todd–Coxeter-metoder för analys av ändliga grupper, ritning av grafer och flyttalsberäkningar med multipel precision. Det har en symbolisk källkodsfelsökare för Maxima-kod. Maxima bygger på det ursprungliga Macsyma som utvecklades vid MIT på 1970-talet. Det är mycket tillförlitligt, har bra skräpsamling och saknar minnesläckor. Det levereras med hundratals självtester.', 'Detta paket innehåller ett traditionellt Emacs-gränssnitt tillsammans med ett nyare imaxima-gränssnitt som stöder inbäddade bilder och HTML-export i ett specialiserat imath-läge.'])}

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
