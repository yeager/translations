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
EXPECTED_SOURCE = {'iotop': 'feef8c5ad1bce75a12d9d1f416bd4786491e228ed7c307f848867844a3d5bef7', 'unison': '0d9ba4409f46cc9a8334084f0ca7a460cfe38ab405d5ab704f385f46d9674865', 'extlinux': '034fff2e6f032277e0c07993cdd562fadd537f9f513a5dbc18862600a0b7ef5a', 'glusterfs-client': '4eb64c6a9b5367f1903d5f401d924d1997d2f998a659d40e3d8860b64deb1c24', 'libgrpc29t64': '3d3962c28cb813f316d023c9889c26128c57b8263a9f2dcdf532d2e2cc94f6b4', 'clang-21': 'd8a214e38caf21bdfc65bd4d349e9954ffc22e5544606cb0ddb50b9dcec422c8', 'libclang-common-21-dev': 'df42784c56c7edace2a51fdad26aa522a07ad2609cb34dc22778c4d87cf7f5b4', 'libwayland-client++1': '3a92348ad59348e02bfb7962d470009c27436dda3899a100de3cccc0db9770fc', 'libwayland-cursor++1': '4eccf95b79ae679fb746fdef23c9fe4592b85ff95e53cff473fe73b9f345f77f', 'libwayland-egl++1': '3008561dcb77906f66baceef611f5e26cfe9563b9f2f4ea8382385c6a91016b0', 'libopenscenegraph161': 'a508724ed1a2b909f692c0196dfd38ca1f4c55fe4e98c8a05ef05689bf76cd3e', 'php8.6-bcmath': 'c2b7b2f0ccf13f9a797fb6a66b89aa0ce5947a1ccc677cbb83453e72c42fc91a', 'libyaml-cpp0.9': 'a153da7379a5fbc8cbac13439d612960147b977975f7b9e27d681e00527e2ac4', 'php8.6-bz2': '86c73fe62ce5f71403e3ca77571abd09fa44efd288fe0a15be5f30eb6e6444a7'}  # gitleaks:allow - public source SHA256
TEXT = {'iotop': ('Enkel I/O-övervakare liknande top', ['iotop gör för I/O-användning vad top(1) gör för processoranvändning. Det övervakar information om I/O-användning som Linux-kärnan tillhandahåller och visar en tabell över processernas aktuella I/O-användning. Det är användbart för att besvara frågan ”Varför arbetar disken så mycket?”.', 'iotop kan bara köras under Linux 2.6.20 eller senare med byggkonfigurationsalternativen CONFIG_TASKSTATS, CONFIG_TASK_DELAY_ACCT, CONFIG_TASK_IO_ACCOUNTING och CONFIG_VM_EVENT_COUNTERS aktiverade.']), 'unison': ('Verktyg för filsynkronisering för Unix och Windows', ['Unison är ett verktyg för filsynkronisering för Unix och Windows, skrivet i OCaml. Det låter två repliker av en samling filer och kataloger lagras på olika värdar (eller olika diskar på samma värd), ändras separat och sedan bringas i överensstämmelse genom att ändringarna i varje replik överförs till den andra.', 'Unison har flera fördelar jämfört med olika synkroniseringsmetoder som CVS, Coda, rsync och Intellisync. Unison kan köras på och synkronisera mellan Windows och många UNIX-plattformar. Unison kräver inga root-rättigheter, systemåtkomst eller kärnändringar för att fungera. Det kan synkronisera ändringar i filer och kataloger i båda riktningarna, på samma dator eller över ett nätverk med ssh eller en direkt socketanslutning.', 'Överföringar optimeras med en version av rsync-protokollet, vilket gör det lämpligt för långsammare länkar. Unison har en tydlig och exakt specifikation och är motståndskraftigt mot fel tack vare sin noggranna hantering av replikerna och sina interna strukturer.']), 'extlinux': ('Samling starthanterare (startladdare för Linux ext2/ext3/ext4, btrfs och xfs)', ['syslinux är en samling startladdare som för närvarande stöder DOS FAT- och NTFS-filsystem (SYSLINUX), Linux-filsystemen ext2/ext3/ext4, btrfs och xfs (EXTLINUX), nätverksstart med PXE (PXELINUX) eller ISO 9660-CD-ROM (ISOLINUX).', 'Detta paket innehåller startladdaren för Linux-filsystemen ext2/ext3/ext4, btrfs och xfs (EXTLINUX).']), 'glusterfs-client': ('Klustrat filsystem (klientpaket)', ['GlusterFS är ett klustrat filsystem som kan skalas till flera petabyte. Det sammanför olika lagringsnoder över Infiniband RDMA eller TCP/IP till ett stort parallellt nätverksfilsystem. GlusterFS är ett av de mest avancerade filsystemen när det gäller funktioner och utbyggbarhet. Det lånar ett kraftfullt koncept kallat Translators från GNU Hurd-kärnan. Mycket av koden i GlusterFS finns i användarrymden och är lätt att hantera.', 'Detta paket tillhandahåller GlusterFS-klientverktyget.']), 'libgrpc29t64': ('Generellt RPC-ramverk med hög prestanda', ['Ett modernt ramverk med öppen källkod för fjärrproceduranrop (RPC) som kan köras var som helst. Det låter klient- och serverprogram kommunicera transparent och gör det enklare att bygga sammankopplade system.', 'Detta paket tillhandahåller gRPC-bindningarna för C.']), 'clang-21': ('Kompilator för C, C++ och Objective-C', ['Clang-projektet är en frontände för C, C++, Objective C och Objective C++ som bygger på LLVM-kompilatorn. Målet är att erbjuda ett alternativ till GNU Compiler Collection (GCC).', 'Clang implementerar hela ISO C++ 1998, 11, 14 och 17 samt stöder större delen av C++20.']), 'libclang-common-21-dev': ('Clang-bibliotek – gemensamt utvecklingspaket', ['Clang-projektet är en frontände för C, C++, Objective C och Objective C++ som bygger på LLVM-kompilatorn. Målet är att erbjuda ett alternativ till GNU Compiler Collection (GCC).', 'Clang implementerar hela ISO C++ 1998, 11, 14 och 17 samt stöder större delen av C++20.', 'Detta paket innehåller Clangs generella huvudfiler.']), 'libwayland-client++1': ('Waylands kompositörsinfrastruktur – C++-bindningar för klientbiblioteket', ['Wayland är ett protokoll för kommunikation mellan en kompositör och dess klienter samt en C-biblioteksimplementation av protokollet. Kompositören kan vara en fristående bildskärmsserver som använder Linux-kärnans grafiklägesinställning och evdev-inmatningsenheter, ett X-program eller själv en Wayland-klient. Klienterna kan vara traditionella program, X-servrar (rotlösa eller i helskärm) eller andra bildskärmsservrar.', 'Detta paket innehåller C++-bindningarna för klientsidans bibliotek för Wayland-protokollet.']), 'libwayland-cursor++1': ('Waylands kompositörsinfrastruktur – C++-bindningar för pekarbiblioteket', ['Wayland är ett protokoll för kommunikation mellan en kompositör och dess klienter samt en C-biblioteksimplementation av protokollet. Kompositören kan vara en fristående bildskärmsserver som använder Linux-kärnans grafiklägesinställning och evdev-inmatningsenheter, ett X-program eller själv en Wayland-klient. Klienterna kan vara traditionella program, X-servrar (rotlösa eller i helskärm) eller andra bildskärmsservrar.', 'Detta paket innehåller C++-bindningarna för biblioteket för att hantera pekare i Wayland-protokollet.']), 'libwayland-egl++1': ('Waylands kompositörsinfrastruktur – C++-bindningar för EGL-biblioteket', ['Wayland är ett protokoll för kommunikation mellan en kompositör och dess klienter samt en C-biblioteksimplementation av protokollet. Kompositören kan vara en fristående bildskärmsserver som använder Linux-kärnans grafiklägesinställning och evdev-inmatningsenheter, ett X-program eller själv en Wayland-klient. Klienterna kan vara traditionella program, X-servrar (rotlösa eller i helskärm) eller andra bildskärmsservrar.', 'Detta paket innehåller C++-bindningarna för biblioteket som implementerar Waylands EGL-plattform.']), 'libopenscenegraph161': ('3D-scengraf, delade bibliotek', ['Ett portabelt grafikverktygspaket på hög nivå för utveckling av grafikprogram med hög prestanda, såsom flygsimulatorer, spel, virtuell verklighet och vetenskaplig visualisering. Genom att tillhandahålla ett objektorienterat ramverk ovanpå OpenGL befriar det utvecklaren från att implementera och optimera grafikanrop på låg nivå och erbjuder många ytterligare verktyg för snabb utveckling av grafikprogram.', 'Detta paket innehåller de delade biblioteken.']), 'php8.6-bcmath': ('BCMath-modul för PHP', ['Detta paket tillhandahåller BCMath-modulerna för PHP.', 'PHP (rekursiv akronym för PHP: Hypertext Preprocessor) är ett allmänt använt skriptspråk med öppen källkod för allmänna ändamål som lämpar sig särskilt väl för webbutveckling och kan bäddas in i HTML.']), 'libyaml-cpp0.9': ('YAML-tolk och -generator för C++', ['yaml-cpp är ett C++-bibliotek för att tolka och generera data i YAML 1.2, ett människoläsbart format för dataserialisering.', 'Detta paket tillhandahåller körbiblioteket för yaml-cpp.']), 'php8.6-bz2': ('bzip2-modul för PHP', ['Detta paket tillhandahåller bzip2-modulerna för PHP.', 'PHP (rekursiv akronym för PHP: Hypertext Preprocessor) är ett allmänt använt skriptspråk med öppen källkod för allmänna ändamål som lämpar sig särskilt väl för webbutveckling och kan bäddas in i HTML.'])}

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
