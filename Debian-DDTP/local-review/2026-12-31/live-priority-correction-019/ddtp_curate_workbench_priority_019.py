#!/usr/bin/env python3
"""Stage source-compared corrections for live workbench descriptions."""
import fcntl,json,textwrap,time
from ddtp_workbench_semantic_stage import ROOT,LOG,EVIDENCE,complete_records,stage,source_held
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import verify_description,validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

TEXT={
 'libspring-instrument-java':('Modulärt programramverk för Java/J2EE – instrumentering',[
  'Spring är ett skiktat programramverk för Java/J2EE som ger Java-utvecklare stor frihet och samtidigt erbjuder väldokumenterade och lättanvända lösningar för vanliga arbetssätt i branschen.',
  'Detta paket tillhandahåller org.springframework.instrument.jar och org.springframework.instrument.tomcat.jar. De gör det möjligt att väva in beroenden vid inläsning (LTW).']),
 'libxcb-ewmh-dev':('Hjälpbibliotek för X C Binding – ewmh, utvecklingsfiler',[
  'Detta paket innehåller de headerfiler och biblioteksfiler som behövs för att bygga programvara med libxcb-ewmh, som tillhandahåller hjälpfunktioner för klienter och fönsterhanterare för EWMH.',
  'Modulen xcb-util tillhandahåller ett antal bibliotek som bygger på libxcb, kärnbiblioteket för X-protokollet, och några av tilläggsbiblioteken. Dessa experimentella bibliotek tillhandahåller praktiska funktioner och gränssnitt som gör det råa X-protokollet mer användbart. Några av biblioteken tillhandahåller också klientkod som inte strikt tillhör X-protokollet men som traditionellt har tillhandahållits av Xlib.']),
 'adwaita-qt6':('Portering av GNOME:s Adwaita-tema till Qt 6',[
  'Adwaita-Qt tillhandahåller en portering till Qt 6 av Adwaita-temat, som är GNOME:s standardstil.',
  'För att använda det, starta dina Qt-program med parametern “-style Adwaita” eller exportera miljövariabeln QT_STYLE_OVERRIDE=Adwaita. För den mörka versionen, använd Adwaita-Dark i stället för Adwaita.']),
 'gambas3-gb-gui':('Väljare för grafiskt verktygsbibliotek i Gambas',[
  'Gambas är en fri utvecklingsmiljö som bygger på en Basic-tolk med objekttillägg, ungefär som Visual Basic(tm), men det är ingen klon.',
  'Detta paket laddar gb.gtk3 eller gb.qt6 och gör ditt program mer skrivbordsvänligt. Om miljövariabeln GB_GUI är inställd laddar gb.gui den komponent som anges av variabelns värde.']),
 'rust-clippy':('Kodkontrollverktyget Clippy för Rust',[
  'Rust är ett blockstrukturerat uttrycksspråk som använder klammerparenteser. Det liknar visuellt språkfamiljen C men skiljer sig avsevärt i syntaktiska och semantiska detaljer. Det är utformat med storskalig programmering i åtanke, alltså att skapa och upprätthålla både abstrakta och operativa gränser som bevarar stora systems integritet, tillgänglighet och samtidighet.',
  'Det stöder en blandning av imperativ procedurprogrammering, samtidig aktörsprogrammering, objektorienterad programmering och rent funktionell programmering. Rust stöder också generisk programmering och metaprogrammering i både statiska och dynamiska former.',
  'Detta paket innehåller clippy, ett verktyg som hittar vanliga misstag och förbättrar din Rust-kod, samt en samling med över 400 kompatibla kodkontroller.',
  'Kodkontrollerna är indelade i kategorier med en standardnivå för varje kontroll. Du kan välja hur mycket Clippy ska påpeka genom att ändra kontrollnivån per kategori.',
  'Clippy är integrerat i byggverktyget cargo och är tillgängligt via cargo clippy.'])
}

def main():
 staged={r['package'] for r in json.loads(EVIDENCE.read_text())}
 latest={}
 for e in complete_records(LOG):
  if e.get('item') and e.get('package') in TEXT:latest[e['package']]=e['item']
 accepted=[]
 for name,(short,paras) in TEXT.items():
  if name in staged or name not in latest:continue
  old=latest[name]
  if source_held(old):continue
  assert sha(old['original_short'],old['original_long'])==old['source_sha256']
  long='\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',
                      break_long_words=False,break_on_hyphens=False) for p in paras)
  row=dict(old,candidate_short=short,candidate_long=long,language_checked=True,
           second_pass_checked=False,live_source_checked=True)
  if structure_issues(row['original_long'],long) or issues(row):
   print(name,'language held',issues(row),flush=True);continue
  validate(row)
  try:
   time.sleep(8)
   desc,published=verify_description(row,delay=8,with_publication=True)
  except (OSError,ValueError,RuntimeError) as exc:
   print(name,'live check deferred',type(exc).__name__,flush=True);continue
  if published:
   print(name,'already has Swedish on DDTP',flush=True);continue
  entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
             item=row,status='compared',manual_note='Assistant compared English and Swedish terminology, meaning and identifiers.',
             compared_at=time.time())
  accepted.append((row,entry))
  print(name,'source verified',desc,flush=True)
 if accepted:
  with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
   fcntl.flock(lock,fcntl.LOCK_EX)
   stage(accepted)
if __name__=='__main__':main()
