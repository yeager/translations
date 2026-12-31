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
EXPECTED_SOURCE = {'rust-clippy': '75156d86e393ee43a80effc18d4c50b0147ba0e3beec304980c50eb9d24f2caa', 'libopencryptoki0': '06685b6d4461e64a2a14b3524c1e3880b77b3db6c7e269e00d6dda493841721d', 'librime-bin': 'b34ad0086161171a32723d0d4ba2756b178e8e92852be5c17f00359ea1426f20', 'libbasicusageenvironment2': '2d1c63f540a66563be8b6a835017c97e28409834772ad7cd2bbd8df73e575188', 'fonts-povray': '05d1ba2735cc429a548e614140b16d88711a6adc596f40dd2effa8a7108ce657', 'libmoosex-markasmethods-perl': '9ce026db82ca9ba65bfe60e7978bae64466d12c5c074edbc3a88238a0d6b6df5'}  # gitleaks:allow - public source SHA256
TEXT = {'rust-clippy': ['Rust-lintverktyg', ['Rust är ett uttrycksspråk med klammerparenteser och blockstruktur. Det liknar visuellt språkfamiljen kring C men skiljer sig avsevärt i syntaktiska och semantiska detaljer. Det är utformat för att hantera frågor vid programmering i stor skala, det vill säga att skapa och upprätthålla gränser, både abstrakta och operationella, som bevarar stora systems integritet, tillgänglighet och samtidighet.', 'Det stöder en blandning av imperativa procedurstilar, samtidiga aktörsstilar, objektorienterade och rent funktionella stilar. Rust stöder även generisk programmering och metaprogrammering i både statiska och dynamiska stilar.', 'Detta paket innehåller clippy, ett lintverktyg för att upptäcka vanliga misstag och förbättra din Rust-kod, samt en samling med över 400 kompatibla kontroller.', 'Kontrollerna delas in i kategorier som var och en har en standardnivå. Du kan välja hur mycket Clippy ska hjälpa dig genom att ändra kontrollnivån per kategori.', 'Clippy är integrerat i byggverktyget cargo och kan användas via cargo clippy.']], 'libopencryptoki0': ['PKCS#11-implementation (bibliotek)', ['openCryptoki är en implementation av standarden PKCS#11 Cryptographic Token Interface. Det innehåller drivrutiner och bibliotek för att aktivera IBM:s kryptografiska maskinvara, såsom kryptografiska enheter för Trusted Computing Platform (TPM), samt en programvarutoken för testning.', 'Detta paket innehåller biblioteket.']], 'librime-bin': ['Rime-inmatningsmotor – verktyg', ['RIME är en förkortning av Rime Input Method Engine.', 'RIME är en lättviktig och utbyggbar motor för inmatningsmetoder som stöder olika inmatningsscheman, däribland teckenbaserade metoder, romaniseringsbaserade metoder och metoder för kinesiska dialekter. Den kan sätta samman fraser och meningar intelligent och ge mycket korrekta utdata med traditionella kinesiska tecken. RIME:s plattformsoberoende kärnbibliotek är skrivet i C++ och kan fungera enhetligt på olika plattformar med operativsystemsspecifika omslag.', 'Detta paket tillhandahåller RIME:s körbara verktyg.']], 'libbasicusageenvironment2': ['multimediabibliotek för RTSP-strömning (klassen BasicUsageEnvironment)', ['Koden för medieströmning från live555.com är en uppsättning C++-bibliotek för multimedieströmning med öppna standardprotokoll (RTP/RTCP, RTSP, SIP). Med biblioteken kan man bygga program som strömmar, tar emot och bearbetar MPEG-, H.263+- eller JPEG-video och flera ljudkodekar. De kan enkelt utökas med stöd för fler kodekar. De kan också användas för att bygga grundläggande RTSP- eller SIP-klienter och servrar.', 'Detta paket innehåller biblioteket BasicUsageEnvironment som definierar en konkret implementation (underklasser) av klasserna UsageEnvironment för användning i enkla konsolprogram. Läshändelser och fördröjda operationer hanteras med en select()-loop.']], 'fonts-povray': ['typsnitt för Persistence of Vision-strålspåraren (3D-renderare)', ['POV-Ray är en fullfjädrad strålspårare. Strålspårare simulerar objekt och ljuskällor i verkligheten för att beräkna fotorealistiska datorgenererade bilder. På grund av strålspårningens natur kräver processen mycket processorkraft, men ger mer realistiska bilder än renderingstekniker i realtid. I POV-Ray kan du till exempel modellera ett glasprisma och se ett spektrum i den resulterande bilden.', 'POV-Ray är i sig ett kommandoradsverktyg som tar emot scenbeskrivningar skrivna på ett särskilt lättbegripligt språk för att framställa strålspårade bilder eller till och med bildsekvenser för animationer. Du kan skriva scenbeskrivningarna för hand eller använda externa verktyg för att generera hela eller delar av scenen.', 'Detta paket innehåller de typsnitt som medföljer povray.']], 'libmoosex-markasmethods-perl': ['Moose-tillägg för att markera funktioner som metoder', ['MooseX::MarkAsMethods är en Perl-modul som gör det enkelt att markera vissa funktioner som Moose-metoder. Det låter andra paket, såsom namespace::autoclean, arbeta utan att ta bort dina överlagringar. Efter användning av MooseX::MarkAsMethods känner Class::MOP igen överlagringarna som metoder, och både klassutökning och sammansättning från roller med överlagringar fungerar som avsett.', 'Som standard kontrollerar modulen överlagringar och markerar dessa funktioner som metoder.', "namespace::autoclean anropas för att rensa bort sådant som inte är metoder när 'autoclean => 1' skickas till import eller use."]]}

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
