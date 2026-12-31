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
EXPECTED_SOURCE = {'libio-socket-ip-perl': '7d75ea6406b0d59fb6c53bdf9d214c0ee312cf06efc84c3a7a6b9916caf02a22', 'golang-github-containers-common': '59d72f535a24e8fd7feafa108cc185f9b747831488aa0ed7e6ac9e9af7f2c365', 'golang-github-containers-image': '50fd37e0e30e51ff0e8aa050d5438ff03082fb444cf80114b69364bef236d896', 'hyperv-daemons': 'a02ecd010a488dc4c1bb36958f98cac86ae2cba2dd4d62ed5b79766465146dca', 'libpam-cgfs': 'ca74fd66be71fecf8b8683a99cb2515be2cd578ab4bb4dbfc6cc1bed03a4f362', 'ifenslave': '86985e13d54c04329bda429420c56b4b6d2af3716886b66dd278d38382d47035', 'python3-uvicorn': 'b3736a55ef46502d4415ad5574d215f7d1d741cec795bf6ff4d1b2197170e828', 'gnome-shell-extension-prefs': '348c6aab565375b065a03b01a34e3739592278dc0b1864aa6a18d06f0e873f91', 'liblxqt2': '1dafa859d97441c37c853db23890d7247114ce2275ecea29cd6c1472d803abf1', 'libteckit0': 'a2db38c087588b98abbd46b4136b02e75ea9d94cfb8b10520f46285a01b709f3', 'gir1.2-shumate-1.0': '649700fc9cd5b378e42ba12631c3482e2a2da62e834975d4a39be7ef470e30a6', 'libkvazaar7': '228424bd7b53b402b2e9a5770ae95a68f0414224f5ccf1ca226afe1edb71f276'}  # gitleaks:allow - public source SHA256
TEXT = {'libio-socket-ip-perl': ['Modul för protokolloberoende användning av IPv4- och IPv6-uttag', ['IO::Socket::IP ger ett protokolloberoende sätt att använda IPv4- och IPv6-uttag. Det går att skapa nya anslutningar genom att ange värdnamn och tjänstenamn eller portnummer. Det går också att ta emot anslutningar med uttag som lyssnar på lokala portar.', 'Det använder funktionen getaddrinfo i Socket::GetAddrInfo för att omvandla par av värdnamn och tjänstenamn till uppsättningar av möjliga adresser att ansluta till. Det gör att IPv6 kan användas där systemet stöder det, samtidigt som endast IPv4 används som reserv på system som saknar stöd för IPv6.', 'Det tillhandahåller ett API som i de flesta vanliga fall kan ersätta IO::Socket::INET direkt. De flesta konstruktorargument och metoder tillhandahålls på ett kompatibelt sätt.']], 'golang-github-containers-common': ['Gemensamma filer för förråden github.com/containers', ['Detta paket innehåller gemensamma konfigurationsfiler för andra containerprojekt.']], 'golang-github-containers-image': ['Konfigurationsfiler och manualsidor för förråden github.com/containers', ['Detta paket innehåller dokumentation och konfigurationsfiler för andra containerprojekt.']], 'hyperv-daemons': ['Stöddemoner för Linux som körs på Hyper-V', ['En samling demoner för Linux-gäster som körs på Hyper-V.', 'hv_kvp_daemon tillhandahåller tjänsten för nyckel-värde-par (KVP), som låter värden hämta och ställa in gästens IP-nätverkskonfiguration. Detta kräver hjälpskript som för närvarande inte ingår.', 'hv_vss_daemon tillhandahåller tjänsten för volymskuggkopior (VSS), som låter värden frysa gästens filsystem när en ögonblicksbild tas.']], 'libpam-cgfs': ['PAM-modul för hantering av cgroups för LXC', ['LXCFS tillhandahåller ett FUSE-baserat filsystem för att förbättra LXC-upplevelsen i containrar.', 'Detta tillhandahåller en insticksmodul för pluggbar autentisering (PAM) som ger inloggade användare en uppsättning cgroups som de kan administrera. Det möjliggör exempelvis oprivilegierade containrar och sessionshantering genom spårning av processer i cgroups.']], 'ifenslave': ['Konfigurera nätverksgränssnitt för parallell dirigering (bonding)', ['Detta är ett verktyg för att ansluta och koppla bort underordnade nätverksgränssnitt från en bonding-enhet. En bonding-enhet fungerar som en vanlig Ethernet-enhet gentemot kärnan, men skickar ut paketen via de underordnade enheterna med en enkel turordningsschemaläggare. Detta möjliggör enkel lastbalansering, liknande den kanalsammanslagning eller trunkning som används i switchar.', 'Kärnan måste ha stöd för bonding-enheter för att ifenslave ska vara användbart.']], 'python3-uvicorn': ['ASGI-serverimplementation med uvloop och httptools (Python 3)', ['Uvicorn är en snabb ASGI-server som bygger på uvloop och httptools. Den stöder för närvarande HTTP/1.1 och WebSockets.', 'Uvicorn är utformat med särskild hänsyn till anslutnings- och resurshantering för att ge en robust serverimplementation. Målet är att hantera fel hos antingen servern eller klienten på ett smidigt sätt och att tåla dåligt fungerande klienter eller överbelastningsattacker.', 'Detta paket innehåller Python 3-versionen av biblioteket.']], 'gnome-shell-extension-prefs': ['GNOME Shell-tillägg – grafisk inställning (övergångspaket)', ['Detta är ett övergångspaket. Det kan tas bort utan risk.']], 'liblxqt2': ['Delade bibliotek för skrivbordsmiljön LXQt', ['LXQt är en avancerad, lättanvänd och snabb skrivbordsmiljö baserad på Qt-teknik. Den har anpassats för användare som värdesätter enkelhet, snabbhet och ett intuitivt gränssnitt. Till skillnad från de flesta skrivbordsmiljöer fungerar LXQt bra även på mindre kraftfulla datorer.', 'Detta paket innehåller de delade bibliotek som behövs av skrivbordsmiljön LXQt.']], 'libteckit0': ['Bibliotek för teckenkodningskonvertering', ['TECkit är en verktygssats för konvertering mellan teckenkodningar. Det erbjuder ett enkelt format för att beskriva mappningen mellan äldre 8-bitarskodningar och Unicode samt en uppsättning verktyg som använder sådana beskrivningar för att konvertera text mellan 8-bitarskodningar och Unicode.', 'Det innehåller också en kompilator för ett språk för mappningsbeskrivningar som tillåter dubbelriktad konvertering, så att samma beskrivning används för konvertering både till och från Unicode.', 'Detta paket innehåller de delade biblioteken libTECkit och libTECkit_Compiler.']], 'gir1.2-shumate-1.0': ['GTK4-widgetar för inbäddade kartor – GIR-bindningar', ['Det stöder ett flertal fria kartkällor som OpenStreetMap, OpenCycleMap, OpenAerialMap och Maps for free.', 'Detta paket kan användas av andra paket som använder GIRepository-formatet för att generera dynamiska bindningar.']], 'libkvazaar7': ['HEVC-kodare – delat bibliotek', ['Kvazaar är en prisbelönt akademisk videokodare med öppen källkod för den avancerade standarden High Efficiency Video Coding (HEVC/H.265).', 'Kvazaar utvecklas i C och optimeras med SSE/AVX-intrinsics. Utvecklingen samordnas av Ultra Video Group vid Tammerfors universitet i Finland.', 'Kvazaar innehåller alla kodningsverktyg för profilerna Main, Main 10 och Main Still Picture i HEVC. Den modulära källkoden underlättar parallellisering på processorer med många kärnor och hårdvaruacceleration av algoritmerna.', 'Denna plattformsoberoende HEVC-kodare riktar sig till x86, x64, PowerPC och ARM.', 'Detta paket innehåller det delade biblioteket.']]}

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
