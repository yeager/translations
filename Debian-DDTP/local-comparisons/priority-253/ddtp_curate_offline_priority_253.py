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
EXPECTED_SOURCE = {'tix': '1ea81593a51c6b06a9518ec66c3f1277245c9e3e39da1aaa29f80e397ee67544', 'dput': '1f6eb7f85e5fe5c438bc2df6fcfbcceeb05fffe69dc4a103b358dcf12a50bc0c', 'libxxf86vm-dev': '241ec7405a1d11a1f57c3ef67e89234883de66b410e3069d2d6bb52a7e1d732f', 'tali': 'a039603f65c399188fcaea1d4d78a32754b555715a777e19228357c3d8cc4fb6', 'gnome-klotski': '271104aa94da2fb9ada21fa0272f2900d8d60f00c481c7ee1294ed9d83135ace', 'libemail-abstract-perl': '48471d673cbc987d4c1a31dbf5e02b55a45aa5207ebcae19c9ab55bbe2a9aacf', 'libgmic1': '90271f66b7fe7386bbd84dc6aac461286a221b49cf6152c946748a563aba64d0', 'lua-expat': '5af7455733ea84800f3cbcb81e7f84f1e8a83c7ebc4738fa31a678ce558c0c2c', 'osspd-pulseaudio': '9f0fef1124b7620c610f657ad5fd33524c0fd254293619c80a20d2557c938c08', 'php-pgsql': 'dae613bd0e3d47ab1dad37d906cb962e20401181b26ae573f0e8add0c52d350c', 'junit': 'f33cbf102c2c5db6ba395a0f3e8149e8be2652ce33590207b54492774daa7dfe', 'libpresage-data': 'c82450e95a939aaff5186039a8ced4e122d811d74057acc0c1e055298eb16f76', 'kio-gdrive': '9d31e351d99efb48cd3b97fe1405134c8a407cf4c00cae5aef5096c919dcd81d'}  # gitleaks:allow (public source SHA-256 hashes)
TEXT = {'tix': ['Bibliotek för Tk – körmiljöpaket', ['Tix-biblioteket för Tk utökar Tk med nya gränssnittselement såsom delade fönster, hierarkiska listor, mappar, kombinationsrutor och hjälpballonger, med mera.', 'Tix har ett bra utseende och beteende. Dessutom underlättar Tix konstruktionen av sammansatta gränssnittselement och har även ett fullständigt C-gränssnitt.']], 'dput': ['Verktyg för uppladdning av Debianpaket', ['DPut är verktyget för uppladdning av Debianpaket. Kommandot ”dput” laddar upp ett eller flera paket till Debianarkivet.', 'Detta paket innehåller också kommandot ”dcut”, som kan generera och/eller ladda upp en kommandofil till uppladdningskön för Debians FTP-arkiv.', '”dput” kör några tester för att kontrollera att paketet följer Debian Policy. Det kan också köra Lintian på paketet före uppladdning och/eller köra ”dinstall” i simuleringsläge när en lämplig uppladdningsmetod används.', 'DPut är främst avsett för Debian-ansvariga, men kan även vara användbart för dem som underhåller lokala APT-arkiv.']], 'libxxf86vm-dev': ['Bibliotek för X11:s XFree86-videolägestillägg (headerfiler för utveckling)', ['libXxf86vm tillhandahåller ett gränssnitt till XFree86-VidModeExtension, som låter klientprogram hämta och ange videotimningar i detalj. Det används särskilt av programmet xvidtune.', 'Detta paket innehåller headerfilerna för utveckling för biblioteket i libxxf86vm1. Andra än utvecklare har sannolikt liten nytta av paketet.', 'Mer information om X.Org finns på\n<URL:http://www.X.org>', 'Denna modul finns på\ngit://anongit.freedesktop.org/git/xorg/lib/libXxf86vm']], 'tali': ['Tärningsvariant av poker med mindre pengar', ['GNOME Tali är ett slags poker som spelas med tärningar. Du kastar fem tärningar tre gånger och försöker få bästa möjliga hand. Vid de två omkasten får du kasta valfritt antal av tärningarna.']], 'gnome-klotski': ['Klotski-pusselspel för GNOME', ['Detta är en klon av det populära spelet Klotski. Målet är att med musen flytta ett mönstrat block till en bestämd plats med så få drag som möjligt. Andra block måste flyttas ur vägen.']], 'libemail-abstract-perl': ['Enhetligt gränssnitt till e-postrepresentationer', ['Email::Abstract ger modulutvecklare möjlighet att skriva kod för e-posthantering som är oberoende av representationen. Tidigare behövde man antingen ange vilken e-postklass som krävdes eller skapa ett nytt objekt från grunden. Med Email::Abstract kan man utföra vissa enkla operationer på ett objekt oavsett dess underliggande representation.']], 'libgmic1': ["GREYC's Magic for Image Computing – delat bibliotek", ["G'MIC är ett öppet och fullfjädrat ramverk för bildbehandling med flera olika användargränssnitt för att konvertera, manipulera, filtrera och visualisera bilddata, från endimensionella skalära signaler till tidssekvenser av flerspektrala volymbilder i 3D.", 'Detta paket innehåller det delade biblioteket.']], 'lua-expat': ['Bindningar till libexpat för Lua', ['Detta paket innehåller bindningarna till biblioteket expat.']], 'osspd-pulseaudio': ['OSS-proxydemon – PulseAudio-bakände', ['OSS-proxydemonen är en implementation av OSS-ljudenheter (/dev/[a]dsp och /dev/mixer) i Linux användarrymd med hjälp av CUSE. Den stöder för närvarande vidarebefordran av OSS-ljudströmmar till PulseAudio och ALSA.', 'Detta paket innehåller bakänden för PulseAudio till osspd.']], 'php-pgsql': ['PostgreSQL-modul för PHP [standard]', ['Detta paket tillhandahåller en PostgreSQL-modul för PHP.', 'PHP (en rekursiv akronym för PHP: Hypertext Preprocessor) är ett välanvänt, öppet skriptspråk för allmänt bruk som är särskilt lämpat för webbutveckling och kan bäddas in i HTML.', 'Detta är ett beroendepaket som är beroende av standardversionen av PHP (för närvarande 8.6).']], 'junit': ['Ramverk för automatiserad testning i Java', ['JUnit är ett enkelt ramverk för att skriva och köra automatiserade tester. Som politisk gest hyllar det programmerare som testar sin egen programvara.']], 'libpresage-data': ['Intelligent plattform för prediktiv textinmatning (datafiler)', ['Presage är en intelligent plattform för prediktiv textinmatning.', 'Detta paket innehåller de statistiska exempeldatafiler och förkortningsfiler som presage behöver.']], 'kio-gdrive': ['KIO-åtkomst till GDrive', ['KIO GDrive gör det möjligt för KIO-anpassade program, såsom Dolphin, Kate och Gwenview, att komma åt och redigera filer i Google Drives molnlagring.']]}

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
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
