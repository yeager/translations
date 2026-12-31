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

# Exact source revisions used for this curated batch.
EXPECTED_SOURCE = {'libhttp-daemon-perl': '70b7d512b5d4fa51881b9701d1ab8d074a3181aef7597255a126c71f9faacee8', 'tcl8.6': '9ffc25ff54313c48031ad1837185301dc092d64e83ae587115c90505a9cf9e59', 'xxd': '104ee6d9b097e628dd219d7f1ae250f1bb932f3c002fc15ad9cae40ebc5bf0e8', 'libtpms0': '0aeb0682f5b9f666f9a2cbe2836de47f8dad77df60685ad8c95461d1652fad84', 'hyperv-daemons': 'a02ecd010a488dc4c1bb36958f98cac86ae2cba2dd4d62ed5b79766465146dca', 'mate-desktop-common': '5cbca92e8f06d5e775f784d5e3ec4a1886bfa7d23881d4e5f3217cc4a7c1e8fd', 'libluajit-5.1-common': '61e79725b4003e05960297d98f12d4a09e2c6b4a61f4840816033bcc187144ee', 'libgsound0t64': '3aa307110151ff87c2b248d8a5b27178906f3f9636ff26ff57b524bbfe75ab2e', 'plasma-discover-backend-flatpak': '7bb7ca3cd88fb177a432abaa9297e3607347ddbd249e922c546338be9040f5e1', 'cmake': 'c8feff5ed37009ed050713b6f12e0de049ea9e72fcbf5edfefb37912ff9aaae4', 'libreoffice-java-common': 'a9885d89e5b593980d70cb0eb7b90c9d25bf0cade92c8cb608ae0074459566dd', 'docker-cli': 'f7bf18e79809b5bd1dec870898552d65e1e3e909807a933f42079c9674a5c018', 'libtexlua53-5': '22c39ca6f4201e733152a0df256703978182e45e740d9d33d19990c5507c4ea0', 'libreoffice-base': 'd8933943321fe322c6a9bc6c732c4fc1f071f89df6bc6687ad82b0655bbad2e6', 'libgusb2a': 'f101eb663330b07f62f8bcec1b1e3eb0c6e1ecde6320d93ce5054a859a56eddb', 'liblibreoffice-java': '5bcc6834e987d9e60de166540b2d9fccd7a9c7c99ed2b9c04e16c95de74ef7ae', 'osinfo-db': 'f74f14e218e91510d4a7647cbebdb19a99c6b08811f07879f4d977fe4030e625', 'evolution-plugin-bogofilter': 'b81534500aac0aebda55dedb4c2e63eab3490ba7d674e78d99d0e3c5481a3351'}  # gitleaks:allow - public source SHA256 digests

TEXT = {
 'libhttp-daemon-perl': ('Enkel HTTP-serverklass', [
  'Instanser av klassen HTTP::Daemon är HTTP/1.1-servrar som lyssnar på en sockel efter inkommande förfrågningar. HTTP::Daemon är en underklass till IO::Socket::IP, så det går också att utföra sockeloperationer direkt på den.',
  'Metoden accept() återvänder när en anslutning från en klient är tillgänglig. Returvärdet är ett HTTP::Daemon::ClientConn-objekt, som är en annan underklass till IO::Socket::IP. Ett anrop till get_request() på objektet läser data från klienten och returnerar ett HTTP::Request-objekt. ClientConn-objektet tillhandahåller också metoder för att skicka tillbaka olika svar.',
  'Denna HTTP-demon anropar inte fork(2) åt dig. Ditt program, det vill säga användaren av HTTP::Daemon, ansvarar för att anropa fork om det är önskvärt. Observera också att användaren ansvarar för att generera svar som överensstämmer med HTTP/1.1-protokollet.']),
 'tcl8.6': ('Tcl (Tool Command Language) v8.6 – skal', [
  'Tcl är ett kraftfullt, lättanvänt, inbäddningsbart och plattformsoberoende tolkat skriptspråk. Detta paket innehåller Tcl-skalet som behövs för att köra Tcl-skript. Denna version har trådstöd.']),
 'xxd': ('Verktyg för att skapa eller återställa en hexdump', [
  'xxd skapar en hexdump av en angiven fil eller standardinmatningen. Det kan också omvandla en hexdump tillbaka till dess ursprungliga binärform.']),
 'libtpms0': ('TPM-emuleringsbibliotek', [
  'Libtpms är ett bibliotek som tillhandahåller TPM-funktionalitet. Det används av paketet swtpm.']),
 'hyperv-daemons': ('Stöddaemoner för Linux som körs på Hyper-V', [
  'En svit med daemonstrar för Linux-gäster som körs på Hyper-V.',
  'hv_kvp_daemon tillhandahåller tjänsten för nyckelvärdespar (KVP), som gör det möjligt för värden att hämta och ställa in gästens IP-nätverkskonfiguration. Detta kräver hjälpskript som för närvarande inte ingår.',
  'hv_vss_daemon tillhandahåller tjänsten för volymskuggkopiering (VSS), som gör det möjligt för värden att frysa gästens filsystem när en ögonblicksbild tas.']),
 'mate-desktop-common': ('Bibliotek med gemensamt API för olika MATE-moduler (gemensamma filer)', [
  'MATE-komponenten mate-desktop innehåller biblioteket libmate-desktop, programmet mate-about och några dokument som gäller hela skrivbordet.',
  'Biblioteket libmate-desktop tillhandahåller ett API som delas av flera skrivbordsprogram men som av olika skäl inte kan ingå i plattformen.',
  'Detta paket innehåller de arkitekturoberoende filerna.']),
 'libluajit-5.1-common': ('Gren av LuaJIT som underhålls av OpenResty (gemensamma filer)', [
  'Detta paket innehåller filer som behövs av LuaJIT-tolken med JIT-kompilering och av dess inbäddningsbara version, biblioteket.']),
 'libgsound0t64': ('Litet bibliotek för att spela upp systemljud', [
  'GSound är ett litet bibliotek för att spela upp systemljud. Det är avsett att användas via GObject-introspektion och är ett tunt gränssnitt runt C-biblioteket libcanberra.',
  'Detta paket innehåller det delade biblioteket.']),
 'plasma-discover-backend-flatpak': ('Discover för programhantering – Flatpak-bakände', [
  'Discover är en grafisk programhanterare för Plasma-arbetsytan. Den hjälper användare att enkelt och snabbt hitta program och annan programvara som de kanske vill installera.',
  'Detta paket innehåller en bakände för Flatpaks paketeringssystem.']),
 'cmake': ('Plattformsoberoende byggsystem med öppen källkod', [
  'CMake används för att styra kompileringen av programvara med enkla plattforms- och kompilatoroberoende konfigurationsfiler. CMake skapar plattformens egna makefiler och arbetsytor som kan användas i den kompilatormiljö du väljer. CMake är avancerat nog för att stödja komplexa miljöer som kräver systemkonfiguration, generering av förprocessorer och kod samt instansiering av mallar.']),
 'libreoffice-java-common': ('Kontorssvit – arkitekturoberoende Java-stödfiler', [
  'LibreOffice är en fullfjädrad kontorssvit som i stort sett kan ersätta Microsoft(R) Office direkt.',
  'Detta paket innehåller de arkitekturoberoende filerna för Java-stödet i LibreOffice, såsom Java-klasser, skript och konfigurationsavsnitt.']),
 'docker-cli': ('Körmiljö för Linux-containrar – klient', [
  'Detta paket innehåller klientbinärfilen "docker" för kommunikation med en körande Docker-demon.',
  'Se paketet "docker.io" för den fullständiga Docker-demonen.']),
 'libtexlua53-5': ('TeX Live: Lua 5.3, modifierat för LuaTeX', [
  'Lua 5.3-biblioteket så som det används i LuaTeX.']),
 'libreoffice-base': ('Kontorssvit – databas', [
  'LibreOffice är en fullfjädrad kontorssvit som i stort sett kan ersätta Microsoft(R) Office direkt.',
  'Detta paket innehåller databaskomponenten för LibreOffice.']),
 'libgusb2a': ('GLib-gränssnitt runt libusb1', [
  'GUsb är ett GObject-gränssnitt runt libusb1 som gör det enkelt att utföra asynkrona styr-, bulk- och avbrottsöverföringar med korrekt avbrytning och integration i en huvudloop.',
  'Detta paket innehåller det delade biblioteket GUsb.']),
 'liblibreoffice-java': ('LibreOffice UNO-körmiljö – Java-bibliotek', [
  'Uno Runtime Environment (URE) är den välkända UNO-komponentmodellen i LibreOffice, paketerad som en separat produkt.',
  'Detta paket innehåller de offentliga Java-biblioteken.']),
 'osinfo-db': ('Databasfiler för operativsystem', [
  'libosinfo är ett GObject-baserat biblioteks-API för att hantera information om operativsystem, hypervisorer och de (virtuella) maskinvaruenheter som de kan stödja. Det tillhandahåller API:er för att matcha och identifiera optimala enheter när ett operativsystem ska distribueras på en hypervisor.',
  'Detta paket innehåller själva databasfilerna.']),
 'evolution-plugin-bogofilter': ('Standardinsticksmoduler för Evolution (bogofilter)', [
  'Evolution är en grupprogramsvit som integrerar e-post, kalender, adressbok, uppgiftslista och verktyg för anteckningar.',
  'Detta paket innehåller modulen bogofilter för skräppostfiltrering i Evolution.']),
}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  if name not in EXPECTED_SOURCE:continue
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
