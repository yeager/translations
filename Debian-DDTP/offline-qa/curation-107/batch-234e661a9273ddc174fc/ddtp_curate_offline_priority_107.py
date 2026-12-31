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
EXPECTED_SOURCE = {'folks-common': 'f2a5b629675dc617a0919e722d0d4750f65f98cfe0d03cc5436647471c3fe9dc', 'libfolks-eds26': '922145c6e2c4502bcbc19c8461490f073e304c3688bddbfe453585535572e331', 'libmpdclient2t64': '0d1623ed25dee69c4a363781cd9fd9e21a228dad28d330a8b5540bcefe9c561a', 'libmateweather1t64': '7adb8d54f0b8976f9f267e7174c292a1ef55813033f4420c286698c553373ad7', 'eom': 'fe6cd49c3c11f6c0ee2bfab50d4380fa61b2ce1b575e3f38f2908ab6187308d8', 'eom-common': 'd386e68fb41916cd70065ba3be78b22520527e73b0e68de4f1f68c133cbf2238', 'libqt5sql5-mysql': '4738ddee02fdc9fa014cfeb710efe2f537919bf0cff63d11682938eba0d92e9f', 'python3-pathspec': 'f41d767969cac12bb2d40fad774639b7e94d25a494cff5111779793fc74c6e9d', 'libfm-data': '55aab5208edbd7d2c040e0df6b26c99a0d9fa2fe21fba6ca0bfa64343eb67c1c', 'alsa-topology-conf': 'e2b6cb877c0f92aab5fdb226ea94781fbf09441fa1969b27634fbb6a438b9049', 'libqtermwidget6-2': '8cee6f060ebd462e9ef1ad8e30af67cf9f79f2eb050e15a7aa2d136cd74c1ec4', 'qtermwidget-data': '68c7d9b2d12d13fc5cf01564cd5fd6b273f50df9d7d0b235f748ea66d1b80c8e'}  # gitleaks:allow - public source SHA256
TEXT = {'folks-common': ('bibliotek som sammanför personer till metakontakter (gemensamma filer)', ['libfolks är ett bibliotek som sammanför personer från flera källor, till exempel Telepathys anslutningshanterare och på sikt Evolution Data Server, Facebook med flera, för att skapa metakontakter.', 'Detta paket innehåller gemensamma filer (översättningar) som används av folks-komponenter.']), 'libfolks-eds26': ('bakände för Evolution Data Server till libfolks', ['libfolks är ett bibliotek som sammanför personer från flera källor, till exempel Telepathys anslutningshanterare och på sikt Evolution Data Server, Facebook med flera, för att skapa metakontakter.', 'Detta paket innehåller EDS-bakänden för libfolks.']), 'libmpdclient2t64': ('klientbibliotek för Music Player Daemon', ['libmpdclient tillhandahåller ett API för att kommunicera med Music Player Daemon (MPD). Det erbjuder ett asynkront lågnivå-API som känner till MPD-protokollets syntax samt ett synkront API på högre nivå som implementerar MPD-kommandona och tolkar alla svar.', 'Detta paket innehåller det delade biblioteket.']), 'libmateweather1t64': ('delat MateWeather-bibliotek', ['libmateweather är ett bibliotek för att hämta väderinformation från onlinetjänster för ett stort antal platser.', 'Detta paket innehåller det delade biblioteket.']), 'eom': ('bildvisaren Eye of MATE', ['eom, eller Eye of MATE, är en enkel bildvisare för skrivbordet MATE som använder biblioteket gdk-pixbuf. Det kan hantera stora bilder och zooma och rulla med konstant minnesanvändning. Målen är enkelhet och att följa standarder.']), 'eom-common': ('bildvisaren Eye of MATE (gemensamma filer)', ['eom, eller Eye of MATE, är en enkel bildvisare för skrivbordet MATE som använder biblioteket gdk-pixbuf. Det kan hantera stora bilder och zooma och rulla med konstant minnesanvändning. Målen är enkelhet och att följa standarder.', 'Detta paket innehåller de arkitekturoberoende filerna.']), 'libqt5sql5-mysql': ('MySQL-databasdrivrutin för Qt 5', ['Detta paket innehåller MySQL-insticksmodulen för Qt 5.', 'Installera det om du tänker använda eller skriva Qt-program som ska komma åt en MySQL-databas.']), 'python3-pathspec': ('hjälpbibliotek för mönstermatchning av filsökvägar enligt gitignore (Python 3)', ['pathspec är ett hjälpbibliotek för mönstermatchning av filsökvägar. Hittills ingår endast Gits wildmatch-mönstermatchning, som i sin tur härstammar från Rsyncs wildmatch. Git använder wildmatch för sina gitignore-filer.', 'Detta paket installerar biblioteket för Python 3.']), 'libfm-data': ('stöd för filhantering (gemensamma data)', ['LibFM tillhandahåller funktioner för filhantering ovanpå GLib/GIO genom ett praktiskt API på högre nivå.', 'Detta paket innehåller kärnbibliotekets gemensamma data.']), 'alsa-topology-conf': ('konfigurationsfiler för ALSA-topologi', ['Detta paket innehåller konfigurationsfiler för ALSA-topologi som kan användas av libasound2 för viss ljudmaskinvara.', 'ALSA står för Advanced Linux Sound Architecture.']), 'libqtermwidget6-2': ('terminalemuleringskomponent för Qt 6 (delade bibliotek)', ['QTermWidget är en inbäddningsbar Qt-komponent med Unicode-stöd som kan användas som inbyggd konsol eller terminalemuleringskomponent.', 'Detta paket tillhandahåller de delade biblioteken.']), 'qtermwidget-data': ('terminalemuleringskomponent för Qt 6 (datafiler)', ['QTermWidget är en inbäddningsbar Qt-komponent med Unicode-stöd som kan användas som inbyggd konsol eller terminalemuleringskomponent.', 'Detta paket tillhandahåller datafiler som översättningar, tangentbordslayouter och färgscheman.'])}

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
