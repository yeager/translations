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
EXPECTED_SOURCE = {'libkf6texteditor-bin': 'a6bd90cfbbf405e83325ba9a5c3759d6d1525abdc06d264ba4b98dfb33693cfa', 'libvirt-glib-1.0-0': '03d84b2bf57a9b2b6a375ca1e7405513699993a2756a2f60c48d50ba1eeed4a7', 'docker-compose': 'aa98976a4c2669c36f973fb07d113eb6c435988ec61b646840398fbbadf1befa', 'libnetcdf22': 'ef513f18f266f65851d1249f7fc18caf4c77e8a89e52515b3cadc0676a4b7566', 'libavformat63': 'c63abec4206a5d5fa79e355dde673be977fa6f924451963694d87d283626627e', 'libopenmpi40': '12afa1a6aeda8b580478a4cd55954b003a4fde9cf943ac80942b33d86f8529d0', 'php8.6-common': '8c7a40360c1afe145eb3f68e87f8748137d43f27f20915cd8f89cc91ee677681', 'php8.6-readline': 'b9f7aee127f2a90559488f6c5bd63d4786fb25f027ca294a362a0098cf44378e', 'libmagickcore-7.q16-10-extra': '15d2d783629aa0e795f9f4c3b2277219a793fc70a56feb229e14f8cf8eb02250', 'libmlt7': '383051130f05d7c3230f61b5df6eed3e6b50269a09e23a3b676beab653d3d638', 'libvidstab1.2': '8280133415eea0bdba4487b6b1bc897e979924364db13aad1c339403989424df', 'libqhull-r8.0': '5f13608afa0266b01d5563f0b8bf75502be357cd42e786abbd6951322264d4c1', 'llvm-21-linker-tools': '32c6800665e0a412040595329764b459824af82388c180e60eb98e0fd58a7ff6', 'libgfortran-14-dev': 'f120fdd5db360c4f378abc112576f21842f8d6349e6863c8c9c6a4ce885d3299', 'libgoffice-0.10-10t64': 'd806df9ba48e440dff7fefc15086911771f87e24dc1bcad3b000ef2de7952116'}  # gitleaks:allow - public source SHA256
TEXT = {'libkf6texteditor-bin': ('Avancerad textredigering av ren text (binärfiler)', ['KTextEditor-gränssnitten, även kallade KTE-gränssnitten, är en uppsättning väldefinierade gränssnitt som ett program eller bibliotek kan implementera för att erbjuda avancerad textredigering. Program som använder gränssnittet kan därmed låta användaren välja vilken implementation av redigeringskomponenten som ska användas. Den enda implementationen just nu är Kate Editor Component (Kate Part).', 'Detta paket innehåller hjälpprogrammens binärfiler.']), 'libvirt-glib-1.0-0': ('Bibliotek för libvirt-mappning till GLib och GObject', ['Biblioteket libvirt-glib underlättar integration av libvirts händelser och API i GLib- och GObject-baserade program.', 'Bibliotekets API/ABI anses fortfarande vara instabilt.']), 'docker-compose': ('Definiera och kör program med flera containrar med Docker (program)', ['Docker Compose är ett verktyg för att köra program med flera containrar på Docker som definierats med Compose-filformatet (https://compose-spec.io). En Compose-fil används för att definiera hur en eller flera containrar som utgör ditt program konfigureras. När du har en Compose-fil kan du skapa och starta ditt program med ett enda kommando:', 'docker compose up']), 'libnetcdf22': ('Gränssnitt för vetenskaplig åtkomst till stora binära datamängder', ['NetCDF (network Common Data Form) är ett gränssnitt för åtkomst till vetenskapliga data och ett fritt distribuerat programbibliotek som tillhandahåller en implementation av gränssnittet. NetCDF-biblioteket definierar också ett maskinoberoende format för representation av vetenskapliga data. Tillsammans stöder gränssnittet, biblioteket och formatet skapande av, åtkomst till och delning av vetenskapliga data.', 'Detta paket innehåller de delade C-körbibliotek som program behöver.']), 'libavformat63': ('FFmpeg-bibliotek med muxare och demuxare för multimediebehållare – körfiler', ['FFmpeg är ett ledande multimedieramverk som kan avkoda, koda, transkoda, muxa, demuxa, strömma, filtrera och spela upp nästan allt som människor och maskiner har skapat. Det stöder de mest obskyra gamla formaten såväl som de allra senaste.', 'Detta bibliotek tillhandahåller ett generellt ramverk för multiplexering och demultiplexering (muxning och demuxning) av ljud-, video- och undertextströmmar. Det omfattar flera muxare och demuxare för multimediebehållarformat. Det stöder också flera in- och utmatningsprotokoll för åtkomst till en medieresurs.', 'Detta paket innehåller körfilerna.']), 'libopenmpi40': ('Bibliotek för meddelandeöverföring med hög prestanda – delat bibliotek', ['Open MPI är ett projekt som förenar teknik och resurser från flera andra projekt (FT-MPI, LA-MPI, LAM/MPI och PACX-MPI) för att bygga ett så bra MPI-bibliotek som möjligt. Open MPI är en helt ny implementation som följer MPI-3.1 och erbjuder fördelar för system- och programvaruleverantörer, programutvecklare och datavetenskapliga forskare.', 'Detta paket innehåller de delade Open MPI-biblioteken.']), 'php8.6-common': ('Dokumentation, exempel och gemensam modul för PHP', ['Detta paket tillhandahåller dokumentationen, exemplen och de gemensamma modulerna för PHP.', 'PHP (rekursiv akronym för PHP: Hypertext Preprocessor) är ett allmänt använt skriptspråk med öppen källkod för allmänna ändamål som lämpar sig särskilt väl för webbutveckling och kan bäddas in i HTML.']), 'php8.6-readline': ('Readline-modul för PHP', ['Detta paket tillhandahåller readline-modulerna för PHP.', 'PHP (rekursiv akronym för PHP: Hypertext Preprocessor) är ett allmänt använt skriptspråk med öppen källkod för allmänna ändamål som lämpar sig särskilt väl för webbutveckling och kan bäddas in i HTML.']), 'libmagickcore-7.q16-10-extra': ('Bibliotek för bildhantering på låg nivå – extra kodekar (Q16)', ['Detta paket lägger till stöd för SVG, WMF, OpenEXR, DjVu och Graphviz i MagickCore.', 'Denna version av libmagickcore-extra har kompilerats för ett kanaldjup på 16 bitar (Q16).']), 'libmlt7': ('Multimedieramverk (körfiler)', ['MLT är ett multimedieramverk med öppen källkod som har utformats och utvecklats för tv-sändningar. Det tillhandahåller en verktygslåda för programföretag, videoredigerare, mediespelare, transkoderare, webbströmning och många fler typer av program. Systemets funktioner tillhandahålls via en samling färdiga verktyg, XML-komponenter för författande och ett utbyggbart insticksmodulbaserat API.', 'Detta paket innehåller filerna som behövs för att köra program som använder multimedieramverket MLT.']), 'libvidstab1.2': ('Bibliotek för videostabilisering (delat bibliotek)', ['Föreställ dig att du har spelat in en fin video med en videokamera, kompaktkamera eller till och med mobiltelefon när du åkte skidor, cyklade eller utövade någon annan sport, och att videon mest skakar.', 'Moderna kameror har hårdvarustabilisering, men den fungerar inte vid riktigt kraftiga vibrationer. Tvärtom börjar mekanismen ibland svänga.', 'Vid.Stab hjälper dig med detta. Det är utformat för att stabilisera även kraftigt skakiga klipp.', 'Detta paket innehåller det delade biblioteket.']), 'libqhull-r8.0': ('Beräkna konvexa höljen och relaterade strukturer (reentrant delat bibliotek)', ['Qhull beräknar konvexa höljen, Delaunay-trianguleringar, halvrymdsintersektioner kring en punkt, Voronoi-diagram, Delaunay-trianguleringar för den mest avlägsna punkten och Voronoi-diagram för den mest avlägsna punkten. Det fungerar i två, tre, fyra och högre dimensioner.', 'Detta paket innehåller den reentranta versionen av det delade C-biblioteket.']), 'llvm-21-linker-tools': ('Modulär kompilator- och verktygskedjeteknik – insticksmoduler', ['LLVM är en samling bibliotek och verktyg som gör det enkelt att bygga kompilatorer, optimerare, kodgeneratorer för just-in-time-kompilering och många andra kompilatorrelaterade program.', 'Detta paket innehåller länkarinsticksmodulerna LLVMgold och LLVMPolly.']), 'libgfortran-14-dev': ('Körbibliotek för GNU Fortran-program (utvecklingsfiler)', ['Detta paket innehåller huvudfilerna och de statiska biblioteksfiler som behövs för att bygga GNU Fortran-program.']), 'libgoffice-0.10-10t64': ('Bibliotek för dokumentcentrerade objekt – körfiler', ['GOffice är ett bibliotek med dokumentcentrerade objekt och verktyg som bygger på GLib och Gtk+.', 'Detta är filerna som behövs för att köra program som använder GOffice.'])}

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
