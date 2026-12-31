#!/usr/bin/env python3
"""Correct eight source-compared drafts, then run all local QA tools."""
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
EXPECTED_SOURCE = {'libio-socket-ip-perl': '7d75ea6406b0d59fb6c53bdf9d214c0ee312cf06efc84c3a7a6b9916caf02a22', 'thunderbird': '9ba3a4779bd0e25395775bf2ea50826c5a6469d7df4b750f7740b7ca818bca81', 'libtotem0': 'abcf80fc22758641f808ca7b5e3ce266866b0f192a6e5e29cbc3b82a01ae6077', 'golang-github-containers-common': '59d72f535a24e8fd7feafa108cc185f9b747831488aa0ed7e6ac9e9af7f2c365', 'gstreamer1.0-gtk3': '8190c1b28f0a554cbe2f00c742454fd2f6e944ffa5b2718622e6a32683c897f2', 'golang-github-containers-image': '50fd37e0e30e51ff0e8aa050d5438ff03082fb444cf80114b69364bef236d896', 'libdee-1.0-4': 'c86eba1bd85ff42881d86dcc06012a777d4abdddafe12168c34ec2713c595409', 'libxml-namespacesupport-perl': '93fdd0c981d678e3868970ef26e2382e09a252c525feef1be1dff08e90e97c7d'}  # gitleaks:allow - public source SHA256 digests

TEXT = {
 'libio-socket-ip-perl': ('Modul för protokolloberoende användning av IPv4- och IPv6-socklar', [
  'IO::Socket::IP tillhandahåller ett protokolloberoende sätt att använda IPv4- och IPv6-socklar. Nya anslutningar kan upprättas genom att ange värdnamn och tjänstenamn eller portnummer. Socklar som lyssnar på lokala portar kan ta emot anslutningar utifrån tjänstenamn eller portnummer.',
  'Modulen använder getaddrinfo-funktionen i Socket::GetAddrInfo för att omvandla par av värdnamn och tjänstenamn till uppsättningar av möjliga anslutningsadresser. Därmed fungerar den med IPv6 när systemet stöder det och faller tillbaka till enbart IPv4 när stödet saknas.',
  'Den tillhandahåller ett API som i de flesta vanliga fall bör kunna ersätta IO::Socket::INET. De flesta konstruktorargument och metoder tillhandahålls på ett kompatibelt sätt.']),
 'thunderbird': ('E-post- och nyhetsklient med stöd för RSS, chatt och integrerat skräppostfilter', [
  'Thunderbird är en e-postklient som lämpar sig för fri distribution. Målet med Thunderbird är att skapa ett fristående e-postprogram för flera plattformar med hjälp av gränssnittsspråket XUL. Det stöder olika e-postkonton oavsett protokoll, exempelvis POP(s) eller IMAP(s), har ett integrerat skräppostfilter som lär sig och gör det enkelt att organisera brev med taggar och virtuella mappar. Fler funktioner kan läggas till genom att installera tillägg.',
  'Thunderbird innehåller också en integrerad kalender för att hantera händelser, händelseinbjudningar och uppgifter i flera kalendrar. Den stöder lokala kalendrar, CalDAV och vanliga ics-filer på CardDAV och WebDAV.',
  'Målet med Thunderbird är att skapa ett fristående e-postprogram för flera plattformar med hjälp av gränssnittsspråket XUL.']),
 'libtotem0': ('Huvudbibliotek för mediaspelaren Totem', [
  'Detta paket innehåller huvudbiblioteket som används av mediaspelaren Totem. Det används av både spelaren själv och insticksmodulerna.',
  'Biblioteket är bara användbart inom Totem. Du bör inte behöva installera detta paket manuellt.']),
 'golang-github-containers-common': ('Gemensamma filer för arkiven på github.com/containers', [
  'Detta paket innehåller gemensamma konfigurationsfiler för andra containerprojekt.']),
 'gstreamer1.0-gtk3': ('GStreamer-insticksmodul för GTK+ 3', [
  'GStreamer är ett ramverk för strömmande medier som bygger på grafer av filter som arbetar med mediedata. Program som använder biblioteket kan göra allt från ljudbehandling i realtid till videouppspelning och nästan allt annat som rör medier. Den insticksmodulbaserade arkitekturen innebär att nya datatyper eller bearbetningsfunktioner kan läggas till genom att installera nya insticksmoduler.',
  'Detta paket innehåller GStreamer-insticksmodulen för GTK+ 3.']),
 'golang-github-containers-image': ('Konfigurationsfiler och manualsidor för arkiven på github.com/containers', [
  'Detta paket innehåller dokumentation och konfigurationsfiler för andra containerprojekt.']),
 'libdee-1.0-4': ('Modell för synkronisering av flera instanser via D-Bus – delat bibliotek', [
  'libdee är ett delat bibliotek som tillhandahåller objekt som underlättar kommunikation mellan flera instanser via D-Bus.',
  'Detta paket innehåller delade bibliotek som används av program.']),
 'libxml-namespacesupport-perl': ('Perl-modul med stöd för enkla generiska namnutrymmen', [
  'XML::NamespaceSupport erbjuder ett enkelt sätt att bearbeta XML-namn som bygger på namnutrymmen. Det hjälper också till att underhålla en karta från prefix till namnutrymmets URI och utför ett antal grundläggande kontroller.']),
}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','assistant_compared') ORDER BY rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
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
