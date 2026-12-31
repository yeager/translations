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
EXPECTED_SOURCE = {'gir1.2-cvc-1.0': '2b4ca6af4949c3258e2490e0240e1cca6fb3ff8f84975b9bf58767c56df3ad26', 'konqueror-data': '20a6d5fe93ff45bc518c31290b9be261c566d3f73a85761581b1bf868dfc37de', 'evolution-plugin-pstimport': '393421b7d3e430c95663f505baebddb1dc65637e77cbee769533ffdf630b00b4', 'libsidplay1v5': '91591d5822c87d5d959e8fb83d993f4da7b4b7ba45b5907d609bb6e44cc4fb5c', 'r-base-core': '1965f3df5b9969f01a59022e4be12d8417f422f5549abe99590a7117e6e42fae', 'libopencv-video410': '22a2c9bc20434d8f36d75494e5a90d0c9d1b0b6353ee48878dce7cc9cb10fb8e', 'libopencv-objdetect410': '93ac434a286a0d9b482807a086d02ce7dc787a545bd15b43c47ead351f7120c6', 'libllhttp9.4': '8bb14ce46b4d487ea2e29afdde803098897ff34a26e39be1f45cb4732a5d1282', 'libsuil-0-0': 'd5f077ba07d90dd2cffa4fda3a2422d4d674b4a3c1e8f6e8d0e9c90dc83c1ee7', 'libmutter-51-0': '09ad655f037fc049863ca5d9fef39f832de7a1b5c6d0ef717d59218a5ad87ed4', 'python3-invoke': '2941aa9569c16b8d9dfb2f791eb46b5feb45351824ad0af783cbb65e32e183cb', 'libv4l-0t64': '3f7a4c8ea29dfe6466bca4bdf5e15d1c055d1dbe1b52b44463fd929f9a1e866e', 'nullmailer': 'c9eef3152312f5461656a48466c2be6e249e63bdb02b0fdefd3dfb892db7e271', 'lxpanel-data': '33a7ddae27e55da10dcaed562a966ecd5630b7f1d047fa6a4f64da5ae097438c', 'libboost-iostreams1.92.0': '4693d1568bd65aa167824c8cd92bc56753e37c9d2cbc532a76746d0e2d544647'}  # gitleaks:allow - public source SHA256 digests

TEXT = {
 'gir1.2-cvc-1.0': ('Introspektionsdata för Cinnamons PulseAudio-abstraktion', [
  'Detta paket innehåller introspektionsdata för Cinnamons PulseAudio-abstraktion.']),
 'konqueror-data': ('Datafiler för Konqueror', [
  'Konqueror är KDE:s webbläsare och en avancerad filhanterare.',
  'Detta paket innehåller de arkitekturoberoende datafilerna för Konqueror.']),
 'evolution-plugin-pstimport': ('Standardinsticksmoduler för Evolution (pstimport)', [
  'Evolution är en grupprogramsvit som integrerar e-post, kalender, adressbok, uppgiftslista och verktyg för anteckningar.',
  'Detta paket innehåller en insticksmodul för Evolution som gör det möjligt att importera Microsoft Outlook-meddelanden från en PST-fil.']),
 'libsidplay1v5': ('Emuleringsbibliotek för SID (MOS 6581)', [
  'Detta är ett delat bibliotek som emulerar C64:s SID-krets (MOS 6581) och processor (6510). Det används av flera uppspelningsprogram, till exempel sidplay, som gör det möjligt att lyssna på *riktigt* många melodier (13.600+) från gamla och nya C64-program samt kompositioner för Amiga. De flesta tillgängliga melodierna från dina favoritspel och demonstrationer, och många fler, finns i High Voltage SID Collection (HVSC). För nedladdningar och information om volontärerna som underhåller samlingen, se HVSC:s webbplats https://www.hvsc.c64.org.']),
 'r-base-core': ('GNU R:s kärna för statistiska beräkningar och grafik', [
  'R är ett system för statistiska beräkningar och grafik. Det består av ett språk och en körmiljö med grafik, en felsökare, åtkomst till vissa systemfunktioner och möjlighet att köra program som lagras i skriptfiler.',
  'R:s utformning har påverkats starkt av två befintliga språk, Becker, Chambers och Wilks S samt Sussmans Scheme. Det resulterande språket liknar S till utseendet, medan den underliggande implementationen och semantiken kommer från Scheme.',
  'Kärnan i R är ett tolkat datorspråk som möjliggör förgreningar och loopar samt modulär programmering med funktioner. De flesta funktioner som användaren ser i R är skrivna i R. För effektivitetens skull kan användaren anropa rutiner skrivna i C, C++ eller Fortran, vilket många av R:s kärnfunktioner gör. R-distributionen innehåller funktionalitet för ett stort antal statistiska metoder och de underliggande tillämpade matematiska beräkningarna. Det finns också en stor uppsättning funktioner som ger en flexibel grafisk miljö för att skapa olika slags datapresentationer.',
  'Dessutom finns flera tusen tilläggspaket tillgängliga från CRAN, Comprehensive R Archive Network. Många finns också som Debian-paket med namn på formen r-cran-<name>.',
  'Detta paket tillhandahåller kärnan i GNU R-systemet. Endast de valfria dokumentationspaketen r-base-html, r-doc-html, r-doc-pdf och r-doc-info har skilts ut för att minska paketets storlek något.']),
 'libopencv-video410': ('Bibliotek för videoanalys i datorseende', [
  'Detta paket innehåller körtidsbiblioteken för videoanalys i OpenCV (Open Computer Vision).',
  'Open Computer Vision Library är en samling algoritmer och exempelkod för olika problem inom datorseende. Biblioteket är kompatibelt med IPL (Intel’s Image Processing Library) och kan använda IPP (Intel’s Integrated Performance Primitives), om det finns tillgängligt, för bättre prestanda.',
  'OpenCV tillhandahåller portabla datatyper och operatorer på låg nivå samt funktioner på hög nivå för videoinhämtning, bildbehandling och analys, strukturanalys, rörelseanalys och objektspårning, objektigenkänning, kamerakalibrering och 3D-rekonstruktion.']),
 'libopencv-objdetect410': ('Bibliotek för objektdetektering i datorseende', [
  'Detta paket innehåller körtidsbiblioteken för objektdetektering i OpenCV (Open Computer Vision).',
  'Open Computer Vision Library är en samling algoritmer och exempelkod för olika problem inom datorseende. Biblioteket är kompatibelt med IPL (Intel’s Image Processing Library) och kan använda IPP (Intel’s Integrated Performance Primitives), om det finns tillgängligt, för bättre prestanda.',
  'OpenCV tillhandahåller portabla datatyper och operatorer på låg nivå samt funktioner på hög nivå för videoinhämtning, bildbehandling och analys, strukturanalys, rörelseanalys och objektspårning, objektigenkänning, kamerakalibrering och 3D-rekonstruktion.']),
 'libllhttp9.4': ('Bibliotek för tolkning av HTTP-meddelanden', [
  'En tolk för HTTP-meddelanden i C, genererad från TypeScript-definitioner för att göra den enklare att underhålla.',
  'Detta paket innehåller det delade biblioteket.']),
 'libsuil-0-0': ('Bibliotek för att läsa in och anpassa användargränssnitt för LV2-insticksmoduler', [
  'Suil gör det möjligt att läsa in ett användargränssnitt från en verktygslåda i ett värdprogram som använder en annan, förutsatt att Suil stöder båda. Värdprogram behöver inte byggas mot eller länkas till andra verktygslådors bibliotek för att använda gränssnitt skrivna med dem. Suil sköter detta vid körning med dynamiskt inlästa moduler. API:et är utformat så att värdprogram inte uttryckligen behöver stödja särskilda verktygslådor. Om Suil stöder en viss verktygslåda får alla värdprogram som använder Suil stöd för den på köpet. Suil stöder för närvarande Gtk3 och Qt5.',
  'Detta paket tillhandahåller det delade biblioteket.']),
 'libmutter-51-0': ('Fönsterhanterarbibliotek från fönsterhanteraren Mutter', [
  'Mutter är en Wayland-skärmserver och ett bibliotek för fönsterhantering och komposition i X11. Det innehåller funktioner för bland annat fönsterhantering, fönsterkomposition, fokusspårning, hantering av arbetsytor, tangentbindningar och bildskärmskonfiguration.',
  'Internt använder det en förgrening av Cogl, ett bibliotek som abstraherar maskinvaruacceleration för att förenkla användningen av OpenGL-pipelines, samt en förgrening av Clutter, en verktygslåda för scengrafer och användargränssnitt.',
  'Detta paket innehåller det delade fönsterhanterarbiblioteket som används av Mutter självt och av gnome-shell.']),
 'python3-invoke': ('Pythonbaserad körning av uppgifter – Python 3.x', [
  'Invoke är ett verktyg och bibliotek för att köra uppgifter i Python (2.6+ och 3.2+). Det hämtar inspiration från flera håll för att ge en kraftfull och ren uppsättning funktioner.',
  'Liksom Rubys Rake och Invokes föregångare Fabric 1.x tillhandahåller det ett rent API på hög nivå för att köra skalkommandon och definiera och ordna uppgiftsfunktioner från en tasks.py-fil.',
  'Från GNU Make har det ärvt betoningen på minimal upprepad kod för vanliga mönster och möjligheten att köra flera uppgifter vid ett enda anrop.',
  'I likhet med de flesta Unix-kommandoradsprogram använder det traditionell flaggbaserad kommandoradstolkning och härleder flaggnamn och värdetyper från uppgifternas signaturer.',
  'Som många av sina föregångare erbjuder det också avancerade funktioner, såsom namnrymder, uppgiftsalias, före- och efteranrop samt parallell körning.',
  'Detta paket innehåller modulen för Python 3.x.']),
 'libv4l-0t64': ('Samling stödbibliotek för video4linux', [
  'libv4l är en samling bibliotek som lägger ett tunt abstraktionslager ovanpå video4linux2-enheter. Syftet med detta lager är att göra det enkelt för programutvecklare att stödja många olika enheter utan att skriva separat kod för olika enheter i samma klass. libv4l består av tre bibliotek, libv4lconvert, libv4l1 och libv4l2.',
  'libv4l1 erbjuder det föråldrade v4l1-API:et ovanpå v4l2-enheter, oberoende av om enheternas drivrutiner stöder v4l1-kompatibilitet, vilket många v4l2-drivrutiner inte gör.',
  'libv4l2 erbjuder v4l2-API:et ovanpå v4l2-enheter och lägger vid behov till libv4lconvert-konvertering som är transparent för programmet.',
  'Detta paket innehåller de delade biblioteken.']),
 'nullmailer': ('Enkel e-posttransportagent för enbart vidarebefordran', [
  'Nullmailer är en ersättnings-MTA för värdar som vidarebefordrar e-post till en fast uppsättning smarta reläer. Den är utformad för att vara enkel att konfigurera och särskilt användbar på underordnade datorer och i chroot-miljöer.']),
 'lxpanel-data': ('LXDE-panelen (datafiler)', [
  'LXPanel är ett grafiskt program för den lätta X11-skrivbordsmiljön LXDE.',
  'Detta paket innehåller de data som panelen behöver.']),
 'libboost-iostreams1.92.0': ('Boost.Iostreams-biblioteket', [
  'Detta paket ingår i samlingen Boost C++ Libraries.',
  'Boost.Iostreams är en samling koncept och mallar som omvandlar modeller av dessa koncept till strömmar och strömbuffertar i C++-standardbiblioteket.']),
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
