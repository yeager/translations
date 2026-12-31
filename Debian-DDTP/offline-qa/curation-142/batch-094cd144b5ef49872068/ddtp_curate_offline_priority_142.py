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
EXPECTED_SOURCE = {'puppet-agent': '1cc7a232667b0c34f5a0f9a4386c25a14bdc6f4a40a75b41acefcb9b37277d2b', 'rustc': '4a323d1059b9e5a5408b9528efc990201993dc9a9784095a0ac00d141b7ff3c2', 'libstd-rust-dev': '77d0ff2a5a058147ddf51fb0a6d10eaf534e05c78526d446667b18ab815a6288', 'gir1.2-xdp-1.0': 'e05d39ddbea03402e7398e694eb99f885f67530aef5a3e78f8fc75887363ac8f', 'libjim0.84': '7822bbb299a007b3710d1c5ec8ccb5f9a3aa6b068470634e70d3977e79731b0d', 'liblxqt-globalkeys-ui2': 'c0d783b33d57ac96e102659707246da7566270a8f3be37fd75cb0f07a1fb474a', 'libinotifytools0': 'd253c842a84df4a4e669f17ead427bb2c1a938092802762d7d56c6fc0b98090d', 'molly-guard': '9dcb1d196084c1fa5f7819e75e905d5fa0eab05992eb4c43005526ab005ec1f7', 'kwayland-integration': 'b9d7a7fbf59a096730df90f9fe1040dc332ad033050dea8319d62fd61d978191', 'fcitx5-frontend-gtk4': 'debb95b2ceabdb770fea6f97088f8a107ad0629e1dcee4e2fc035d91c5d98852', 'papers': '7bc14164e9af91c188660d38e890e6926c095efddedd0c90bb75696d8af19083', 'libtiff-dev': '9d8f247475949e0a014d016484229bda12a7d59e43528643f4feea2aa99c1c43', 'vlc-plugin-base': '3b6c40632082d49d12d63864bbac449326ea1e5cad7d7d4f6836a0583f62f146', 'python3-jupyter-core': '577538329655c0f53dec50adadc57cad43821d1bf8b069f22103cef08602e60f', 'git-lfs': 'b19d4a3a672f814b88529073801731d66c86572967e7cf95a3fc02ac97f86057'}  # gitleaks:allow - public source SHA256
TEXT = {'puppet-agent': ['övergångspaket för openvox-agent', ['Detta är ett övergångspaket för openvox-agent som kan tas bort utan problem.']], 'rustc': ['Rusts systemprogrammeringsspråk', ['Rust är ett uttrycksspråk med klammerparenteser och blockstruktur. Det liknar visuellt språkfamiljen kring C men skiljer sig avsevärt i syntaktiska och semantiska detaljer. Det är utformat för att hantera frågor vid programmering i stor skala, det vill säga att skapa och upprätthålla gränser, både abstrakta och operationella, som bevarar stora systems integritet, tillgänglighet och samtidighet.', 'Det stöder en blandning av imperativa procedurstilar, samtidiga aktörsstilar, objektorienterade och rent funktionella stilar. Rust stöder även generisk programmering och metaprogrammering i både statiska och dynamiska stilar.']], 'libstd-rust-dev': ['Rustrutinbibliotekens standardbibliotek – utvecklingsfiler', ['Rust är ett uttrycksspråk med klammerparenteser och blockstruktur. Det liknar visuellt språkfamiljen kring C men skiljer sig avsevärt i syntaktiska och semantiska detaljer. Det är utformat för att hantera frågor vid programmering i stor skala, det vill säga att skapa och upprätthålla gränser, både abstrakta och operationella, som bevarar stora systems integritet, tillgänglighet och samtidighet.', 'Det stöder en blandning av imperativa procedurstilar, samtidiga aktörsstilar, objektorienterade och rent funktionella stilar. Rust stöder även generisk programmering och metaprogrammering i både statiska och dynamiska stilar.', 'Detta paket innehåller utvecklingsfiler för Rustrutinbibliotekens standardbibliotek, som behövs för att kompilera Rust-program. Det kan också installeras på ett system med en annan värdarkitektur för korskompilering till denna arkitektur.']], 'gir1.2-xdp-1.0': ['bibliotek för Flatpak-portaler – introspektionsdata', ['libportal tillhandahåller C-API:er i GIO-stil för de flesta Flatpak-portalernas D-Bus-gränssnitt. Det är främst avsett för installation i Flatpak-körmiljöer, där program kan använda det för att samverka med portaler. Det kan också användas för att testa portaltjänsterna.', 'Se beskrivningen av paketet xdg-desktop-portal för mer information om portaler.', 'Detta paket kan användas av andra paket som använder GIRepository-formatet för att generera dynamiska bindningar.']], 'libjim0.84': ['kompakt Tcl-implementation – delat bibliotek', ['Jim är en implementation av programspråket Tcl med öppen källkod och litet minnesavtryck. Den implementerar en stor del av Tcl och lägger till funktioner som referenser med skräpsamling, slutningar, ett inbyggt objektorienterat programmeringssystem, kommandon för funktionell programmering, förstklassiga arrayer och UTF-8-stöd. Allt detta med en binär storlek på cirka 100–200 kB beroende på valda alternativ.', 'Detta paket tillhandahåller det delade biblioteket libjim.']], 'liblxqt-globalkeys-ui2': ['demon för registrering av globala kortkommandon (gränssnittsfiler)', ['Demon som används för att registrera globala tangentbordskortkommandon.', 'Detta paket innehåller gränssnittet för LXQt globalkeys.']], 'libinotifytools0': ['hjälpbibliotek för inotify', ['inotify (inode notify) är ett delsystem i Linux-kärnan som övervakar händelser i filsystem och rapporterar dem till program i realtid via ett API.', 'inotify kan användas för att övervaka enskilda filer eller kataloger. När en katalog övervakas returnerar inotify händelser för själva katalogen och för filerna i den.', 'libinotifytools är ett tunt lager ovanpå kärngränssnittet som gör det enkelt att bevaka många filer samtidigt, läsa händelser utan att behöva hantera lågnivå-I/O och använda flera verktygsfunktioner för inotify-relaterad strängformatering.']], 'molly-guard': ['skyddar datorer mot oavsiktlig avstängning och omstart', ['Paketet installerar ett skalskript som åsidosätter de befintliga kommandona shutdown/reboot/halt/poweroff/coldreboot/pm-hibernate/pm-suspend* och först kör en uppsättning skript. Alla måste avslutas utan fel innan molly-guard anropar det riktiga kommandot.', 'Ett av skripten kontrollerar om det finns aktiva SSH-sessioner. Om något av de fyra kommandona anropas interaktivt över en SSH-session uppmanar skalskriptet dig att ange namnet på värden som du vill stänga av. Detta bör ge ett tillräckligt skydd mot oavsiktliga avstängningar och omstarter.']], 'kwayland-integration': ['Wayland-integration för Qt5/KF5', ['Insticksmoduler för Wayland-integrering vid körning för kidletime och kwindowsystem i program som fortfarande körs på Qt5/KDE Frameworks 5.']], 'fcitx5-frontend-gtk4': ['GTK4-inmatningsmodul för fcitx5', ['Fcitx5 är nästa generation av ramverket för inmatningsmetoder fcitx. Det ger en behaglig och modern inmatningsupplevelse med intuitiva grafiska konfigurationsverktyg. Ramverket är mycket utbyggbart och stöder verktygslådorna GTK+ och Qt, DBus-gränssnitt, många olika skrivbordsmiljöer och ett utvecklarvänligt API.', 'Bland de nya funktionerna finns stöd för både Wayland och Xorg samt förmågan att efterlikna ramverket för inmatningsmetoder IBus för bättre kompatibilitet mellan olika Linux-distributioner och skrivbordsmiljöer.', 'Detta paket tillhandahåller fcitx5:s inmatningsmodul. Användare av GTK4-baserade program rekommenderas starkt att installera detta paket för bättre stöd för inmatningsmetoder.']], 'papers': ['PDF-dokumentvisare för GNOME', ['Papers är en enkel visare för dokument med flera sidor. Det kan visa och skriva ut arkiv med serietidningar (CBR, CBT, CBZ, CB7), DjVu-, PDF- och TIFF-filer. När dokumentet stöder det går det också att söka efter text, kopiera text till urklipp, navigera med hypertext och använda bokmärken i innehållsförteckningen.']], 'libtiff-dev': ['TIFF-bibliotek – utvecklingsfiler', ['libtiff är ett bibliotek som stöder Tag Image File Format (TIFF), ett vanligt format för lagring av bilddata. Detta paket innehåller utvecklingsfilerna, det statiska biblioteket och huvudfilerna.']], 'vlc-plugin-base': ['mediespelare och strömningsprogram – grundläggande insticksmoduler', ['VLC är VideoLAN-projektets mediespelare. Det spelar upp MPEG, MPEG-2, MPEG-4, DivX, MOV, WMV, QuickTime, WebM, FLAC, MP3, Ogg/Vorbis, DVD, VCD, poddar och multimedieströmmar från olika nätverkskällor.', 'Detta paket innehåller de flesta insticksmoduler som inte ingår i mer specialiserade insticksmodulpaket.']], 'python3-jupyter-core': ['gemensam grundfunktionalitet för Jupyter-projekt – Python 3', ['Denna programvarukomponent innehåller grundramverket med programklasser och konfigurationer för övriga Jupyter-projekt. Den gör inte så mycket på egen hand.', 'Detta paket installerar biblioteket för Python 3.']], 'git-lfs': ['Git-stöd för stora filer', ['Ett Git-tillägg med öppen källkod för versionshantering av stora filer. Git Large File Storage (LFS) ersätter stora filer som ljudprover, videor, datamängder och grafik med textpekare i Git medan filinnehållet lagras på en fjärrserver.']]}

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
