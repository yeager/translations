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
EXPECTED_SOURCE = {'libva-wayland2': 'dca0728108965af72b1c3cb0885a792547b61b6ea90138f0b4ac6a892c1e3c89', 'libfreetype-dev': '934cabb32a0564dec17cd659f6b15ae7b032313f848a7d4f74ece9262a382864', 'qemu-system-modules-spice': '0149fe02b2041b3be16a589f1c54bbcb5c09a04d45444e2a8082dec4fe2e093d', 'libidn2-dev': 'd6be6e666452fea4db6aea5a0aa31bbcdb517f1a59fb6c0b34e55d2159da3f15', 'plasma-activities-bin': '279c9a7cfa55361e1ac597ec1cb4c980e70d755800cd03e1ae0a8c12921e9976', 'gir1.2-mutter-51': '6a68f65fd46204dd499bc2c555de269b8226f201365d559a532fd48b035ed76e', 'vlc-plugin-skins2': '8b1d5042b3528b552abd2d9c1fb7a1749f21ecd68f4e3cb8ba54d02519e24133', 'gcc-16-x86-64-linux-gnu': 'cc7d1c1de74598dd00c97668d24776000dffb0799c51d23a1ab16c18e59ffa60', 'libopenjph0.33': '42f498b448b4ec583a4b96a72d1916b7b4c75174d3861aef6ec437ea6178eb01', 'libqt6xdg4': 'c8886206b6e3607687f21c6dbef4ae69bee8c66135dfc610c246c219b38bb287', 'libopencv-flann410': 'b8f1004490fed4f6639db306432ee9798662cee45414f6e50b882057206d2ae5', 'apcupsd': 'ada53c55dbac043798bd976abae5be0553165fcce9df2b50880a837724502dab', 'uvcdynctrl': 'cbbe5944bf0861a2f7ea90a47e0a7466094f80b2bb823b36f337410fa815f988', 'libglut3.12': '19be29e085202a223d15e4644aca94b37e2390111ac4986bb1e4fcb6e463e728', 'libopencv-features2d410': '63607a9e255311da0ab240d1ba68577a73cd746ca2a521910e9ee3b805cdd97a', 'libqt6xdgiconloader4': '91b1665357b82c8a8decdc95ddfc56e43953707edfa07e8364987787c0848ba3'}  # gitleaks:allow - public source SHA256 digests

TEXT = {
 'libva-wayland2': ('API för videoacceleration (VA) för Linux – Wayland-körtidsbibliotek', [
  'Video Acceleration API (VA API) är ett bibliotek (”libVA”) och en API-specifikation som möjliggör och ger åtkomst till grafikmaskinvarans (GPU) acceleration för videobearbetning på Linux och UNIX-baserade operativsystem. Accelererad bearbetning omfattar videoavkodning, videokodning, blandning av underbilder och rendering. Specifikationen utformades ursprungligen av Intel för dess serie GMA-grafikmaskinvara (Graphics Media Accelerator). API:et är dock inte begränsat till GPU:er eller Intels maskinvara, eftersom även andra maskinvaror och tillverkare fritt kan använda det för maskinvaruaccelererad videoavkodning.',
  'Detta paket tillhandahåller biblioteket libva-wayland.']),
 'libfreetype-dev': ('FreeType 2-typsnittsmotor, utvecklingsfiler', [
  'FreeType-projektet består av frivilliga som utvecklar fria, portabla programvarulösningar av hög kvalitet för digital typografi. De riktar sig särskilt till inbyggda system och fokuserar på små, effektiva produkter som kan användas överallt.',
  'Detta paket innehåller alla tilläggsfiler som behövs för att utveckla egna program med biblioteket FreeType 2.']),
 'qemu-system-modules-spice': ('Binärfiler för fullständig systememulering i QEMU (spice-skärmmoduler)', [
  'Detta paket tillhandahåller valfria moduler för spice-skärm (qxl och spice-app) och ljudstöd för paketen för fullständig systememulering i QEMU (qemu-system-*).']),
 'libidn2-dev': ('Utvecklingsfiler för internationaliserade domännamn (IDNA2008/TR46)', [
  'Libidn2 implementerar den reviderade algoritmen för internationaliserade domännamn som kallas IDNA2008/TR46.',
  'Detta paket innehåller huvudfiler och bibliotek för statisk länkning.']),
 'plasma-activities-bin': ('Kärnkomponenter för KDE:s aktivitetssystem – kommandoradsverktyg', [
  'När en användare arbetar med en dator finns det tre huvudsakliga områden av kontextinformation som kan påverka systemets beteende. Vem användaren är, var användaren befinner sig och vad användaren gör. Aktiviteter handlar om det sistnämnda.',
  'Detta paket innehåller kommandoradsverktygen för att kommunicera med KDE Activities.']),
 'gir1.2-mutter-51': ('GObject-introspektionsdata för Mutter', [
  'Mutter är en Wayland-skärmserver och ett bibliotek för fönsterhantering och komposition i X11. Det innehåller funktioner för bland annat fönsterhantering, fönsterkomposition, fokusspårning, hantering av arbetsytor, tangentbindningar och bildskärmskonfiguration.',
  'Internt använder det en förgrening av Cogl, ett bibliotek som abstraherar maskinvaruacceleration för att förenkla användningen av OpenGL-pipelines, samt en förgrening av Clutter, en verktygslåda för scengrafer och användargränssnitt.',
  'Detta paket innehåller GObject-introspektionsdata som kan användas för att generera dynamiska bindningar.']),
 'vlc-plugin-skins2': ('Multimediaspelare och strömmare (Skins2-insticksmodul)', [
  'VLC är VideoLAN-projektets mediespelare. Den spelar upp MPEG-, MPEG-2-, MPEG-4-, DivX-, MOV-, WMV-, QuickTime-, WebM-, FLAC-, MP3- och Ogg/Vorbis-filer samt DVD:er, VCD:er, poddsändningar och medieströmmar från olika nätverkskällor.',
  'Detta paket innehåller VLC:s Skins2-gränssnitt.']),
 'gcc-16-x86-64-linux-gnu': ('GNU C-kompilator för arkitekturen x86_64-linux-gnu', [
  'Detta är GNU C-kompilatorn för arkitekturen x86_64-linux-gnu, en relativt portabel optimerande kompilator för C.']),
 'libopenjph0.33': ('Bibliotek för komprimering och dekomprimering av HTJ2K-bilder (körtidsfiler)', [
  'En implementation av High-throughput JPEG2000 (HTJ2K), även känt som JPH, JPEG2000 del 15, ISO/IEC 15444-15 och ITU-T T.814. Biblioteket implementerar endast HTJ2K och stöder funktioner som definieras i JPEG2000 del 1. För wavelettransformer stöds exempelvis endast reversibel 5/3 och irreversibel 9/7.',
  'Detta paket installerar körtidsfilerna.']),
 'libqt6xdg4': ('Implementering av XDG-specifikationerna för Qt (delat bibliotek)', [
  'Detta bibliotek implementerar funktioner i XDG-specifikationerna i Qt. Det ingår i LXQt.',
  'Detta paket tillhandahåller det delade biblioteket.']),
 'libopencv-flann410': ('Bibliotek för klustring och sökning i flerdimensionella rum inom datorseende', [
  'Detta paket innehåller körtidsbiblioteken för klustring och sökning i flerdimensionella rum i OpenCV (Open Computer Vision).',
  'Open Computer Vision Library är en samling algoritmer och exempelkod för olika problem inom datorseende. Biblioteket är kompatibelt med IPL (Intel’s Image Processing Library) och kan använda IPP (Intel’s Integrated Performance Primitives), om det finns tillgängligt, för bättre prestanda.',
  'OpenCV tillhandahåller portabla datatyper och operatorer på låg nivå samt funktioner på hög nivå för videoinhämtning, bildbehandling och analys, strukturanalys, rörelseanalys och objektspårning, objektigenkänning, kamerakalibrering och 3D-rekonstruktion.']),
 'apcupsd': ('Strömhantering för APC UPS (demon)', [
  'apcupsd tillhandahåller strömhantering för APC-produkter, inklusive de flesta modeller i BackUPS-serien (även USB), SmartUPS V/S, SmartUPS (NET/RM) och Matrix-serien.',
  'Det styr och övervakar UPS-enhetens status och låter datorn köras på reservkraft under en angiven tid. Vid ett längre strömavbrott genomför det sedan en kontrollerad avstängning.']),
 'uvcdynctrl': ('Kommandoradsverktyg för att styra v4l2-enheter', [
  'Detta paket tillhandahåller verktygen som behövs för att lägga till leverantörsspecifika styrfunktioner till uvc-enheter.',
  'uvcdynctrl ingår i Webcam Library.',
  'Webcam Library, libwebcam, är avsett att förenkla utvecklingen av webbkameraprogram, främst på Linux men med möjlighet att portas till andra plattformar, särskilt Solaris. Det förverkligar en del av det som det ännu oskrivna video4linux-biblioteket för användarutrymmet alltid var tänkt att vara, ett lättanvänt bibliotek som skärmar av användaren från många av svårigheterna med att använda V4L2-API:et direkt.']),
 'libglut3.12': ('OpenGL-verktygslåda', [
  'GLUT är en fönstersystemoberoende verktygslåda för att skriva OpenGL-program. Den implementerar ett enkelt fönster-API som gör det lätt att lära sig och utforska OpenGL-programmering.',
  'GLUT är avsett för att konstruera små till medelstora OpenGL-program. Det är dock ingen fullständig verktygslåda. Stora program som kräver avancerade användargränssnitt gör därför bättre i att använda verktygslådor för det inbyggda fönstersystemet, såsom GTK+ eller Motif.']),
 'libopencv-features2d410': ('Bibliotek för egenskapsdetektering och deskriptorutvinning i datorseende', [
  'Detta paket innehåller körtidsbiblioteken för egenskapsdetektering och deskriptorutvinning i OpenCV (Open Computer Vision).',
  'Open Computer Vision Library är en samling algoritmer och exempelkod för olika problem inom datorseende. Biblioteket är kompatibelt med IPL (Intel’s Image Processing Library) och kan använda IPP (Intel’s Integrated Performance Primitives), om det finns tillgängligt, för bättre prestanda.',
  'OpenCV tillhandahåller portabla datatyper och operatorer på låg nivå samt funktioner på hög nivå för videoinhämtning, bildbehandling och analys, strukturanalys, rörelseanalys och objektspårning, objektigenkänning, kamerakalibrering och 3D-rekonstruktion.']),
 'libqt6xdgiconloader4': ('Implementering av XDG:s ikoninläsare för Qt (delat bibliotek)', [
  'Detta bibliotek implementerar bakänden för att läsa in ikoner som hanteras enligt XDG Icon Theme Specification i Qt. Det ingår i LXQt.',
  'Detta paket tillhandahåller det delade biblioteket.']),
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
