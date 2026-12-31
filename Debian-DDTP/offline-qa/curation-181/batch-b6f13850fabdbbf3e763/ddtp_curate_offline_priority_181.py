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
EXPECTED_SOURCE = {'thunderbird-l10n-fr': '86e979749f4948c6e430fc11a82132075e2f9bbc0e1de7b36312e3ff746b0732', 'ant': 'de25f325fd32775a4529307bb12298d04786970f5127e93031357830070d8dda', 'fcitx5-module-lua-common': '37918fd79a286dfddbf8bbbf9c05363b04cefea6d03b0ee49dccd2021459cdd1', 'php8.6-cli': '6c3d4c9e3c0b16419c1152d0b8aa05ad64cc060d73264ccc7fb9deb834d82111', 'libtbb-dev': '06da7f1cc9b7d2fad29bfa876e5c8ce574c0bbdfc8b4a98398fa665fb9318141', 'libsigrok4t64': '277349ef8731fa689341bf9470a407091f09eb61c98f0e1334a595280f68dcf4', 'android-libboringssl': '672362976ab3733bd5df74c1d0dc7a63990640dd680f8113a57fba5beaf034cb', 'xdg-desktop-portal-lxqt': '1fbfa0de4f47e361a58cceee67b62a5931b00b0d33fb0add506b875e6d283d31', 'ipython3': 'baadb7f783a727bb843a3f289ba1566b491b1eff6081b39b9d3d3db16de6f0ef'}  # gitleaks:allow - public source SHA256
TEXT = {'thunderbird-l10n-fr': ['franskt språkpaket för Thunderbird', ['Thunderbird är en e-postklient som får distribueras fritt. Målet med Thunderbird är att skapa ett fristående e-postprogram för flera plattformar med gränssnittsspråket XUL.', 'Detta paket innehåller lokaliseringen av Thunderbird till franska.']], 'ant': ['Java-baserat byggverktyg liknande make', ['Apache Ant är ett Java-bibliotek och kommandoradsverktyg som driver processer beskrivna i byggfiler som mål och utökningspunkter med inbördes beroenden. Ant används främst för att bygga Java-program. Det tillhandahåller ett antal inbyggda uppgifter för att kompilera, sätta samman, testa och köra Java-program. Ant kan också användas effektivt för att bygga program som inte är skrivna i Java, exempelvis C- eller C++-program. Mer allmänt kan Ant styra alla slags processer som kan beskrivas i form av mål och uppgifter.', 'Detta paket innehåller skripten och biblioteken för kärnuppgifterna.']], 'fcitx5-module-lua-common': ['Lua-stöd för fcitx5 (gemensamma filer)', ['Fcitx5 är nästa generation av ramverket för inmatningsmetoder fcitx. Det erbjuder en modern och behaglig inmatningsupplevelse med intuitiva grafiska konfigurationsverktyg. Ramverket är mycket utbyggbart med stöd för GTK+- och Qt-verktygslådorna, D-Bus-gränssnitt, många olika skrivbordsmiljöer och ett utvecklarvänligt API.', 'Några av de nya funktionerna är stöd för både Wayland och Xorg samt förmågan att efterlikna IBus Input Method Framework för att ge bättre kompatibilitet mellan olika Linux-distributioner och skrivbordsmiljöer.', 'Detta paket tillhandahåller de arkitekturoberoende filerna för fcitx5:s Lua-modul.']], 'php8.6-cli': ['kommandoradstolk för skriptspråket PHP', ['Detta paket tillhandahåller kommandotolken /usr/bin/php8.6, som är användbar för att testa PHP-skript från ett skal eller utföra allmän skalskriptning.', 'Följande tillägg är inbyggda: Core date filter hash json lexbor libxml openssl pcntl pcre random Reflection session sodium SPL standard uri Zend OPcache zlib.', 'PHP (en rekursiv förkortning för PHP: Hypertext Preprocessor) är ett mycket använt skriptspråk med öppen källkod för allmänna ändamål, särskilt lämpat för webbutveckling, som kan bäddas in i HTML.']], 'libtbb-dev': ['bibliotek för parallellism i C++ – utvecklingsfiler', ['TBB är ett bibliotek som hjälper dig att utnyttja flerkärniga processorers prestanda utan att behöva vara expert på trådar. Det erbjuder uppgiftsbaserad parallellism på högre nivå som abstraherar plattformsdetaljer och trådmekanismer för god prestanda och skalbarhet.', '(Observera att paketet, om du använder i386-arkitekturen med 32-bitars Intel eller kompatibel maskinvara, endast stöder Pentium4-kompatibla och senare processorer.)', 'Detta paket innehåller utvecklingsfilerna för TBB.']], 'libsigrok4t64': ['sigroks drivrutinsbibliotek för maskinvara – delat bibliotek', ['libsigrok är ett delat bibliotek som tillhandahåller grundläggande drivrutiner för åtkomst till maskinvara för logikanalysatorer samt stöd för filformat för in- och utmatning.', 'Detta paket innehåller det delade biblioteket.']], 'android-libboringssl': ['Googles interna förgrening av OpenSSL för Android SDK', ['Android SDK byggs mot en statisk version av BoringSSL, Googles interna förgrening av OpenSSL. Detta paket ska aldrig användas till något annat än Android SDK-paket som redan är beroende av det.', 'BoringSSL uppstod eftersom Google under många år använde OpenSSL på olika sätt och med tiden samlade på sig ett stort antal korrigeringar som underhölls samtidigt som man följde uppströmsversionen av OpenSSL. När Googles produktportfölj blev mer komplex tillkom fler kopior av OpenSSL och arbetet med att underhålla alla dessa korrigeringar på flera ställen växte stadigt.', 'Detta är Android AOSP-förgreningen av BoringSSL, avsedd för Android och dess SDK. BoringSSL länkas alltid statiskt in i program och låses till en viss commit-version. Uppströmsprojektet har inga officiella fristående utgåvor av BoringSSL, så det måste inkluderas separat för varje projekt som använder det.']], 'xdg-desktop-portal-lxqt': ['LXQt-bakände för xdg-desktop-portal', ['xdg-desktop-portal-lxqt är en bakändesimplementation för xdg-desktop-portal som använder Qt/KF5/libfm-qt.']], 'ipython3': ['utökat interaktivt Python 3-skal', ['IPython kan användas som ersättning för standardskalet i Python eller som en komplett arbetsmiljö för vetenskapliga beräkningar (som Matlab eller Mathematica) tillsammans med Pythons vetenskapliga och numeriska verktyg. Det stöder dynamisk inspektion av objekt, numrerade in- och utmatningsprompter, ett makrosystem, loggning och återställning av sessioner, full åtkomst till systemskalet, utförliga och färgade felspårningar, automatiska parenteser och citattecken samt inbäddning i andra Python-program.', 'Detta paket innehåller det faktiska terminalskalet för Python 3.']]}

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
