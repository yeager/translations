#!/usr/bin/env python3
"""Stage source-compared corrections for live workbench descriptions."""
import fcntl,json,textwrap,time
from ddtp_workbench_semantic_stage import ROOT,LOG,EVIDENCE,complete_records,stage,source_held
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import verify_description,validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

TEXT={
 'lomiri-location-service-bin':('Körfiler för Lomiri Location Service',[
  'Tjänsten samlar uppdateringar av position, hastighet och riktning och exporterar dem via D-Bus.',
  'Detta paket innehåller tjänstens körbara fil och manualsidor.']),
 'linux-binary-7.3.11+deb14-amd64':('Linux 7.3.11 för 64-bitars datorer (kärnavbildning)',[
  'Detta paket innehåller kärnavbildningen för Linux 7.3.11 på datorer med AMD64-, Intel 64- eller VIA Nano-processorer.',
  'Detta ger ingen fullständig kärninstallation. Normalt bör du installera linux-image-7.3.11+deb14-amd64.']),
 'gambas3-gb-form-dialog':('Inbyggd komponent för dialogformulär i Gambas',[
  'Gambas är en fri utvecklingsmiljö som bygger på en Basic-tolk med objekttillägg, ungefär som Visual Basic(tm), men det är ingen klon.',
  'Detta är en inbyggd Gambas-komponent som implementerar dialogkontrollen Workspace.']),
 'libeclipse-core-contenttype-java':('Eclipse mekanism för innehållstyper',[
  'Eclipse Platform definierar de ramverk och gemensamma tjänster som tillsammans bildar infrastrukturen för Eclipse som komponentmodell, plattform för rika klienter (RCP) och heltäckande plattform för integrering av verktyg. Kärnkomponenten tillhandahåller grundläggande plattformsinfrastruktur som inte omfattar något användargränssnitt.',
  'Detta paket innehåller komponentpaketet org.eclipse.core.contenttype.']),
 'ruby-uuidtools':('Bibliotek för att skapa UUID:er i Ruby',[
  'UUIDTools utformades som ett enkelt bibliotek för att skapa alla de olika typerna av UUID:er, även kallade GUID:er. Det följer RFC 4122 när det är möjligt.']),
 'libdbus-glib-1-dev':('Föråldrat bibliotek för D-Bus-IPC (utvecklingsfiler)',[
  'D-Bus är en meddelandebuss som används för att skicka meddelanden mellan program. Begreppsmässigt ligger dess komplexitet någonstans mellan råa socklar och CORBA.',
  'Detta paket tillhandahåller utvecklingsfiler för ett föråldrat GLib-baserat D-Bus-bibliotek. Ny kod bör använda GDBus, som ingår i GLib, i stället.',
  'Se beskrivningen av dbus för mer allmän information om D-Bus.']),
 'libptscotch-dev':('MPI-program och bibliotek för partitionering av grafer, nät och hypergrafer',[
  'Paket med headerfiler och bibliotek för PT-SCOTCH, MPI-versionen av scotch. Det är en uppsättning program och bibliotek som implementerar algoritmerna för statisk avbildning och omordning av glesa matriser som utvecklats inom SCOTCH-projektet.']),
 'owftpd':('FTP-demon som ger åtkomst till 1-Wire-nätverk',[
  '1-Wire är en billig låghastighetsbuss för enheter som vädersensorer och tillträdeskontroll. Den kan anslutas till systemet via seriella gränssnitt, USB, I2C och andra gränssnitt.',
  'FTP-demon som ger åtkomst till 1-Wire-nätverk.']),
 'ruby-chef-config':('Standardkonfiguration och konfigurationsinläsning för Chef Infra',[
  'Chef är ett ramverk för systemintegration och ett bibliotek för konfigurationshantering, skrivet i Ruby. Chef tillhandahåller ett Ruby-bibliotek och ett API som kan användas för konfigurationshantering av en hel infrastruktur.',
  'Detta paket tillhandahåller chef-config ompaketerat av Cinc-projektet.',
  'Cinc är en kostnadsfri distribution av programvaran med öppen källkod från Chef Software Inc.']),
 'kde-config-cron':('Gränssnitt för schemaläggning av program',[
  'kde-config-cron är en KDE-konfigurationsmodul för att schemalägga program att köras med bestämda intervall via cron, UNIX-tjänsten för schemaläggning.',
  'Detta paket är en del av KDE:s administrationsmodul.'])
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
