#!/usr/bin/env python3
"""Stage source-compared corrections for live workbench descriptions."""
import fcntl,json,textwrap,time
from ddtp_workbench_semantic_stage import ROOT,LOG,EVIDENCE,complete_records,stage,source_held
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import verify_description,validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

TEXT={
 'owhttpd':('HTTP-demon som ger åtkomst till 1-Wire-nätverk',[
  '1-Wire är en billig låghastighetsbuss för enheter som vädersensorer och tillträdeskontroll. Den kan anslutas till systemet via seriella gränssnitt, USB, I2C och andra gränssnitt.',
  'HTTP-demon som ger åtkomst till 1-Wire-nätverk.']),
 'langford-dkms':('Kärndrivrutiner för Per Vices Noctar IQ-demodulatorkort',[
  'Detta paket innehåller källkoden och byggskripten för drivrutinen som behövs för att använda IQ-demodulatorkortet ”Noctar” (tidigare ”Phi”) från Per Vices.',
  'Om du är osäker på om du behöver detta paket behöver du det inte.']),
 'libscfg2':('C-bibliotek för scfg',[
  'scfg är ett enkelt konfigurationsfilsformat.',
  'Konfigurationsfilen har ett direktiv per rad. Direktiven har namn som följs av parametrar åtskilda av blanksteg. Parametrar kan anges inom citationstecken. Direktiv kan ha underordnade direktiv i block som avgränsas av ”{” och ”}”. Rader som börjar med ”#” är kommentarer.',
  'Detta paket innehåller de delade C-biblioteken.']),
 'libvali1':('Varlink-implementationen ”vali” för C',[
  'vali är en Varlink-implementation för C och en kodgenerator.',
  'Detta paket innehåller de delade C-biblioteken.']),
 'gambas3-gb-settings':('Verktygsklass för Gambas',[
  'Gambas är en fri utvecklingsmiljö som bygger på en Basic-tolk med objekttillägg, ungefär som Visual Basic(tm), men det är ingen klon.',
  'Detta är en komponent skriven i Gambas som tillhandahåller flera verktyg.']),
 'gstreamer1.0-plugins-base-apps':('Hjälpprogram för GStreamer från uppsättningen ”base”',[
  'GStreamer är ett ramverk för strömmande medier som bygger på grafer av filter som arbetar med mediedata. Program som använder biblioteket kan göra allt från ljudbehandling i realtid till videouppspelning och nästan allt annat som rör medier. Arkitekturen bygger på insticksmoduler, så nya datatyper eller bearbetningsmöjligheter kan läggas till genom att installera nya insticksmoduler.',
  'Detta paket innehåller hjälpprogram från ”base”-uppsättningen, en grundläggande exempeluppsättning element.']),
 'krb5-kdc-ldap':('MIT Kerberos nyckelserver (KDC) – LDAP-insticksmodul',[
  'Kerberos är ett system för att autentisera användare och tjänster i ett nätverk. Kerberos är en betrodd tredjepartstjänst. Det innebär att det finns en tredje part (Kerberos-servern) som alla entiteter i nätverket (användare och tjänster, vanligen kallade ”principaler”) litar på.',
  'Detta är MIT:s referensimplementation av Kerberos V5.',
  'Detta paket innehåller LDAP-insticksmodulen för nyckelservern (KDC) och tillhörande verktyg. Modulen gör det möjligt att lagra KDC-data i en LDAP-server i stället för i den lokala standarddatabasen. Den bör installeras på både huvud- och sekundärservrar för KDC som använder LDAP som lagringssystem.'])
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
