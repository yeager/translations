#!/usr/bin/env python3
"""Correct fourteen source-compared drafts, then run all local QA tools."""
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
EXPECTED_SOURCE = {'libkpim6mailcommon6': '8785c45c66081689802d7cd9c06471b9f967ccd6203de1a69ebfdd19d92a67e8', 'libqalculate-data': '93cf7320961b96006b67ba076b985352fff9ce381c4f0b91c587a304023ba50d', 'default-jre': '5a6ad99feb34820dd769bfc702687f0c69dbf9accc1926314129662df0d2dfca', 'cockpit-ws': 'cdbfed9d0a2fc5fa80996c7198a17c8155f432043b21c82b9903c1d965e1671f', 'libpython3.14-minimal': '047d1198d4680d5c10c9610e0b475ef2802ab7f4df6ccc14e7376a3909fdd391', 'libtool': '8f671c54acc6a45415a9abff256baf73a728d9d3fa4e8fc65e7e2f501ca83781', 'nemo-data': '87cd2a7a21fe33ae2f111e1a59177eff1ffc7f9cade6563da60f6eaf629fb4e0', 'gir1.2-gtksource-4': 'c7108afcf0fff19165366381a353c06483b42b1c7a0bdcf052be65bdb380e9b4', 'libsndio7.0': 'a0a9f363a7378b37a5eb0dedb03c635d1ff3ae2cd0b5a0a9b7d814708eb6d896', 'libglycin-2-0': 'a3391153866cc8dd0191b569d495e7341e691b7ecbaa84324e5d2d3caca098be', 'python3-repoze.lru': 'b5a2a484e35e28d6d70066a69ebea9349dc24388c39ae4d95813eed4014b3675', 'libefiboot1t64': '44c7757f699c9d83c6ed58f8c7af90725aeb1be9cfe6918c2b1f589571c45290', 'glycin-thumbnailers': '7c542c12f9f0e3e186b314e841e6f45ae5f0dc151efae75068e0eeeb01c962b7'}  # gitleaks:allow - public source SHA256 digests

TEXT = {
 'libkpim6mailcommon6': ('Hjälpbibliotek för e-post i KDE PIM', [
  'Biblioteket mailcommon tillhandahåller hjälpfunktioner för hantering av e-post.',
  'Detta paket ingår i modulen KDE PIM.']),
 'libqalculate-data': ('Kraftfull och lättanvänd skrivbordskalkylator – data', [
  'Qalculate! är litet och lätt att använda men har stor kapacitet och mångsidighet. Funktionerna omfattar anpassningsbara funktioner, enheter, godtycklig precision, plottning och ett grafiskt gränssnitt med feltolerant inmatning av uttryck på en rad. Det stöder även traditionella knappar som tillval.',
  'Detta paket innehåller de datafiler som libqalculate behöver.']),
 'default-jre': ('Standardkörmiljö för Java eller kompatibla program', [
  'Detta beroendepaket pekar på den körmiljö för Java eller Java-kompatibla program som rekommenderas för denna arkitektur, vilket är openjdk-25-jre för loong64.']),
 'cockpit-ws': ('Cockpits webbtjänst', [
  'Cockpits webbtjänst lyssnar på nätverket och autentiserar användare.',
  'Installera sssd-dbus för att stödja autentisering med klientcertifikat eller smartkort via sssd/FreeIPA.',
  'Installera python3 för att köra cockpit-desktop. Det visar Cockpit i en WebKit-vy eller en webbläsare utan att cockpit.service behöver köras. Funktionen kräver dessutom att antingen gir1.2-webkit2-* eller en webbläsare är installerad.']),
 'libpython3.14-minimal': ('Minimal delmängd av Python-språket (version 3.14)', [
  'Detta paket innehåller några väsentliga moduler. Det används normalt inte på egen hand utan som ett beroende till python3.14-minimal.']),
 'libtool': ('Generellt skript för biblioteksstöd', [
  'Detta är GNU libtool, ett generellt skript för biblioteksstöd. Libtool döljer komplexiteten i att skapa särskilda bibliotekstyper, som delade bibliotek, bakom ett enhetligt gränssnitt. Lägg till de nya generella kommandona för biblioteksbygge i Makefile, Makefile.in eller Makefile.am för att använda libtool. Se dokumentationen för detaljer. Libtool stöder bygge av statiska bibliotek på alla plattformar.',
  'Libtool stöder skapande av bibliotek för C, C++, Fortran och Java.']),
 'nemo-data': ('Filhanterare och grafiskt skal för Cinnamon (datafiler)', [
  'Nemo är den officiella filhanteraren för skrivbordet Cinnamon. Den gör det möjligt att bläddra i kataloger, förhandsvisa filer och starta program som är associerade med dem. Den hanterar också ikonerna på Cinnamon-skrivbordet och fungerar med lokala och fjärranslutna filsystem.',
  'Detta paket innehåller bilder, lokaliseringsfiler och andra data som nemo behöver.']),
 'gir1.2-gtksource-4': ('GIR-filer för GTK+-komponenten för syntaxmarkering', [
  'GtkSourceView är en textkomponent som utökar standardkomponenten GtkTextView i GTK+ 3.x. Den förbättrar GtkTextView med syntaxmarkering och andra funktioner som är typiska för en källkodsredigerare.',
  'Detta paket innehåller information för GObject-introspektion.']),
 'libsndio7.0': ('Litet ljud- och MIDI-ramverk från OpenBSD, körtidsbibliotek', [
  'Sndio är ett litet och enkelt ramverk för ljud och MIDI som utvecklats av OpenBSD-projektet. Det tillhandahåller en lättviktig ljud- och MIDI-server och ett väldokumenterat API i användarutrymmet för enhetlig åtkomst till servern eller ljudmaskinvaran. Sndio är utformat för att fungera väl för både skrivbordsprogram och professionella musikprogram och stöder funktioner som finns i mer komplexa ljudsystem, exempelvis volymkontroll per program, programvarumixning och nätverkstransparens.',
  'Detta paket innehåller sndio-biblioteken för användarutrymmet.']),
 'libglycin-2-0': ('Sandlådeskyddade bildinläsare för GNOME', [
  'Glycin tillhandahåller sandlådeskyddade modulära bildinläsare för att avkoda bilder till GDK-texturer, redigera bilder och extrahera bildmetadata. Glycin är en nyare generation av bildinläsning jämfört med gdk-pixbuf.',
  'Detta paket innehåller ett delat biblioteksgränssnitt för glycin.']),
 'python3-repoze.lru': ('Liten LRU-cacheimplementation och dekorator för Python 3', [
  'repoze.lru är en cache som använder LRU (least recently used). Nycklar och värden som inte används ofta vräks ur cachen snabbare än de som används ofta.',
  'Detta är Python 3-versionen av paketet.']),
 'libefiboot1t64': ('Bibliotek för hantering av UEFI-variabler', [
  'Bibliotek för att hantera UEFI-variabler som rör uppstart.']),
 'glycin-thumbnailers': ('Sandlådeskyddade bildinläsare för GNOME', [
  'Glycin tillhandahåller sandlådeskyddade modulära bildinläsare för att avkoda bilder till GDK-texturer, redigera bilder och extrahera bildmetadata. Glycin är en nyare generation av bildinläsning jämfört med gdk-pixbuf.',
  'Detta paket innehåller miniatyrbildsskaparna för bildfiler.']),
}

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
