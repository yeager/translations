#!/usr/bin/env python3
"""Source-compared Swedish drafts; retain exact revision evidence offline."""
import hashlib
import json
import sqlite3
import subprocess
import sys
import textwrap
import time
from pathlib import Path
from ddtp_offline_review import ROOT, SPOOL, connect
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

TEXT = {
 'libgs10-common': ('Tolk för PostScript och PDF – gemensamma filer', [
  'GPL Ghostscript används för förhandsgranskning och utskrift av PostScript och PDF. Det kan visa PostScript- och PDF-dokument i en X11-miljö, vanligtvis som bakände till ett program som ghostview.',
  'Detta paket innehåller gemensamma arkitekturoberoende filer som behövs av GPL Ghostscript-biblioteket.',
  'Som standard använder GPL Ghostscript ett typsnitt från paketet fonts-droid för att approximera glyfer i PDF-filer där det begärda CJK-TrueType-typsnittet saknas. Om fonts-droid inte är installerat återges dessa glyfer som punkttecken.']),
 'libkf6filemetadata3': ('Bibliotek för att extrahera filmetadata', [
  'Detta bibliotek används för att extrahera filmetadata.',
  'kfilemetadata ingår i KDE Frameworks.']),
 'libxfconf-0-3': ('Klientbibliotek för Xfce4:s konfigurationsgränssnitt', [
  'Detta paket innehåller ett bibliotek som kan användas av alla program som vill fungera som konfigurationshanterare för Xfce4.',
  'Om du tänker använda Xfce4 bör du installera detta paket.']),
 'qml6-module-org-kde-kcmutils': ('Ytterligare API:er för att skriva KConfig-moduler', [
  'KCMUtils tillhandahåller olika klasser för att arbeta med KCModules. KCModules kan skapas med ramverket KConfigWidgets.']),
 'qml6-module-org-kde-desktop': ('Qt Quick Controls 2 – skrivbordsstil', [
  'En liten stil skriven i QML för QtQuickControls2 som är avsedd att användas som standard i QQC2-baserade program på Plasma-skrivbordet.']),
 'libzip5': ('Bibliotek för att läsa, skapa och ändra zip-arkiv (körningsversion)', [
  'libzip är ett C-bibliotek för att läsa, skapa och ändra zip-arkiv. Filer kan läggas till från databuffertar, filer eller komprimerade data som kopieras direkt från andra zip-arkiv. Ändringar som gjorts utan att arkivet stängts kan ångras.',
  'Detta paket innehåller de filer som behövs för att köra program som använder libzip.']),
 'libkpim6mimetreeparser6': ('KDE PIM-bibliotek för tolkning av MIME-träd', [
  'Detta bibliotek implementerar en tolk för MIME-trädet som används av KMail.',
  'Detta paket ingår i KDE PIM-modulen. Paketet innehåller utvecklingsfilerna för biblioteket som tolkar MIME-träd.']),
 'g++-x86-64-linux-gnu': ('GNU:s C++-kompilator för amd64-arkitekturen', [
  'Detta är GNU:s C++-kompilator, en optimerande kompilator för C++ med god portabilitet.',
  'Detta är ett beroendepaket som tillhandahåller GNU:s vanliga C++-korskompilator för amd64-arkitekturen.']),
 'libgimp-3.0-0': ('Bibliotek för GNU Image Manipulation Program', [
  'Detta paket innehåller libgimp-biblioteken som behövs för att köra GIMP och insticksmoduler för GIMP från tredje part.']),
 'libappimage1.0abi1t64': ('Kärnbibliotek för AppImage', [
  'Kärnbiblioteket för AppImage-projektet. Referensimplementering av AppImage-specifikationen. https://appimage.org',
  'AppImage ger utvecklare av originalprogram möjlighet att tillhandahålla ”inbyggda” binärfiler för Linux-användare på samma sätt som för andra operativsystem. Det gör det möjligt att paketera program för vanliga Linux-baserade operativsystem som Ubuntu, Debian, openSUSE, RHEL, CentOS och Fedora. AppImages innehåller alla beroenden som inte kan antas finnas i en tillräckligt aktuell version på varje målsystem och kan köras på de flesta Linux-distributioner utan ytterligare ändringar.',
  'AppImage är formatet och AppImageKit tillhandahåller en referensimplementation.',
  'Detta bibliotek används av vissa verktyg som underlättar installation och användning av AppImages.',
  'Detta paket innehåller biblioteket för libappimage.']),
 'libicu78': ('Internationella komponenter för Unicode (ICU)', [
  'ICU är ett C++- och C-bibliotek som ger robust och fullständigt stöd för Unicode och språkområdesinställningar. Detta paket innehåller körningsbiblioteken för ICU.']),
 'libtesseract5': ('Tesseract OCR-bibliotek', [
  'Tesseract är en motor med öppen källkod för optisk teckenigenkänning (OCR). Den kan användas direkt eller via ett API för att extrahera tryckt text från bilder. Den stöder ett stort antal språk. Detta paket innehåller det delade biblioteket.']),
 'liblangtag1': ('Bibliotek för åtkomst till språktaggar', [
  'liblangtag är ett gränssnittsbibliotek för att komma åt och hantera taggar som identifierar språk enligt RFC 5646.']),
 'libhfstospell11': ('Körningsbibliotek för HFST:s stavningskontroll', [
  'Ett minimalt bibliotek för stavningskontroll baserat på HFST:s optimerade uppslagsformat samt en demonstrationsimplementation av en kommandoradsbaserad stavningskontroll.',
  'Detta paket tillhandahåller körningsbiblioteken för hfst-ospell.']),
 'libllvm21': ('Modulär kompilator- och verktygskedjeteknik – körningsbibliotek', [
  'LLVM är en samling bibliotek och verktyg som gör det enkelt att bygga kompilatorer, optimerare, JIT-kodgeneratorer och andra kompilatorrelaterade program.',
  'Detta paket innehåller LLVM:s körningsbibliotek.']),
 'libdbi1t64': ('Databasoberoende abstraktionslager för C – delat bibliotek', [
  'libdbi implementerar ett databasoberoende abstraktionslager i C, liknande DBI/DBD-lagret i Perl. Genom att skriva en enda generell koduppsättning kan programmerare använda ramverket för att dra nytta av flera databaser och flera samtidiga databasanslutningar.',
  'Detta paket innehåller det delade biblioteket.']),
 'libopencv-dnn410': ('Datorseende – modul för djupa neurala nätverk', [
  'Detta paket innehåller OpenCV:s (Open Computer Vision) modul för djupa neurala nätverk.',
  'Open Computer Vision Library är en samling algoritmer och exempelkod för olika datorseendeproblem. Biblioteket är kompatibelt med IPL (Intel’s Image Processing Library) och kan, om det finns tillgängligt, använda IPP (Intel’s Integrated Performance Primitives) för bättre prestanda.',
  'OpenCV tillhandahåller portabla datatyper och operatorer på låg nivå samt en uppsättning funktioner på hög nivå för videoinhämtning, bildbehandling och analys, strukturanalys, rörelseanalys och objektspårning, objektigenkänning, kamerakalibrering och 3D-rekonstruktion.']),
 'libopencv-calib3d410': ('Datorseende – bibliotek för kamerakalibrering', [
  'Detta paket innehåller OpenCV:s (Open Computer Vision) körningsbibliotek för kamerakalibrering.',
  'Open Computer Vision Library är en samling algoritmer och exempelkod för olika datorseendeproblem. Biblioteket är kompatibelt med IPL (Intel’s Image Processing Library) och kan, om det finns tillgängligt, använda IPP (Intel’s Integrated Performance Primitives) för bättre prestanda.',
  'OpenCV tillhandahåller portabla datatyper och operatorer på låg nivå samt en uppsättning funktioner på hög nivå för videoinhämtning, bildbehandling och analys, strukturanalys, rörelseanalys och objektspårning, objektigenkänning, kamerakalibrering och 3D-rekonstruktion.']),

}



def main():
 db = connect()
 accepted = []
 for name, (short, paras) in TEXT.items():
  found = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? "
                     "AND status IN ('model_pending','needs_check') ORDER BY rank LIMIT 1", (name,)).fetchone()
  if not found:
   continue
  source, old, raw, rank, release = found
  item = json.loads(raw)
  if sha(item['original_short'], item['original_long']) != source or candidate_sha(item) != old:
   raise ValueError('Source or candidate mismatch: ' + name)
  long = '\n .\n'.join(textwrap.fill(p, 79, initial_indent=' ', subsequent_indent=' ',
                                    break_long_words=False, break_on_hyphens=False) for p in paras)
  revised = dict(item, candidate_short=short, candidate_long=long, language_checked=True,
                 second_pass_checked=False, advisory_only=True)
  validate(revised)
  if structure_issues(item['original_long'], long) or issues(revised):
   raise ValueError('Language gate: ' + name + ' ' + str(issues(revised)))
  accepted.append((name, source, old, revised, rank, release))
 if not accepted:
  return
 rows = [r[3] for r in accepted]
 token = hashlib.sha256(json.dumps(rows, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:20]
 batch = SPOOL / ('batch-' + token + '.json')
 if not batch.exists():
  batch.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + '\n')
 subprocess.run([sys.executable, str(ROOT / 'ddtp_alla_granskningar.py'), str(batch)],
                check=True, cwd=ROOT, timeout=900)
 report = json.loads(batch.with_name(batch.stem + '-alla-granskningar.json').read_text())
 assert report['batch_sha256'] == hashlib.sha256(batch.read_bytes()).hexdigest()
 checks = {r['package']: r for r in report['rows']}
 with db:
  for name, source, old, item, rank, release in accepted:
   q = checks[name]
   new = candidate_sha(item)
   if not q['all_five_reports_current'] or q['lint_errors'] or q['candidate_sha256'] != new:
    continue
   updated = db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? "
                        "AND candidate=? AND status IN ('model_pending','needs_check')", (name,source,old)).rowcount
   if not updated:
    continue
   evidence = dict(package=name, source_sha256=source, candidate_sha256=new, item=item,
       status='local_assistant_compared', compared_at=time.time(),
       manual_note='Assistant compared the complete English source and Swedish draft, including technical terms and paragraph coverage.')
   if new == old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 "
               "WHERE package=? AND source=? AND candidate=?",
               (json.dumps(item,ensure_ascii=False),json.dumps(evidence,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT OR IGNORE INTO jobs(package,source,candidate,rank,release,item,status,evidence) "
               "VALUES(?,?,?,?,?,?,'assistant_compared',?)",
               (name,source,new,rank,release,json.dumps(item,ensure_ascii=False),
                json.dumps(evidence,ensure_ascii=False)))
   print(name, 'local comparison recorded', flush=True)
 db.close()


if __name__ == '__main__':
 main()
