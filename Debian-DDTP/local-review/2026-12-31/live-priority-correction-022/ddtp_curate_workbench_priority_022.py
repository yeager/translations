#!/usr/bin/env python3
"""Stage source-compared corrections for live workbench descriptions."""
import fcntl,json,textwrap,time
from ddtp_workbench_semantic_stage import ROOT,LOG,EVIDENCE,complete_records,stage,source_held
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import verify_description,validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

TEXT={
 'libopenxr-loader1':('Inläsningsbibliotek för OpenXR',[
  'OpenXR är en API-specifikation för att skriva portabel programvara för virtuell verklighet (VR) och förstärkt verklighet (AR) på flera plattformar.',
  'Detta paket innehåller OpenXR-inläsaren som OpenXR-baserade program använder för att komma åt den aktiva körmiljön och hantera API-lager.',
  'För att köra OpenXR-baserade program behövs även en OpenXR-körmiljö.']),
 'libsanlock-client1':('Låshanterare för delad lagring (klientbibliotek)',[
  'Sanlock ser till att en enskild disk inte kan användas av mer än en körande virtuell maskin åt gången, oavsett värddator i nätverket.',
  'Detta paket innehåller det publika delade biblioteket för libvirt.']),
 'python3-oslo.concurrency':('Biblioteket oslo.concurrency – Python 3.x',[
  'Biblioteket oslo.concurrency tillhandahåller lösningar för att hantera samtidighet och lås inom OpenStack-projekt.',
  'Detta paket innehåller modulen för Python 3.x.']),
 'sops':('Redigerare för krypterade filer',[
  'SOPS (Secrets OPerationS) är en redigerare för krypterade filer som stöder formaten YAML, JSON, ENV, INI och binärformat. Endast värdena krypteras, medan nycklarna förblir läsbara. Det gör att krypterade filer kan jämföras och granskas i versionshanteringen.',
  'Datanycklar kan skyddas med age, OpenPGP, AWS KMS, GCP KMS, Azure Key Vault, HashiCorp Vault och HuaweiCloud KMS. Flera huvudnycklar kan kombineras, bland annat genom Shamir-delning av hemligheter mellan nyckelgrupper.']),
 'systemtap-sdt-dev':('Utvecklingsfiler för statiskt definierade mätpunkter',[
  'Detta paket innehåller en headerfil och ett körbart program (dtrace) som kan användas för att lägga till statiska mätpunkter i program i användarrymden för bruk med SystemTap.',
  'SystemTap tillhandahåller infrastruktur som förenklar insamlingen av information om det körande Linux-systemet.',
  'Installera paketet systemtap för att kunna skriva nya SystemTap-mätpunkter.']),
 'libkweathercore-data':('Arkitekturoberoende data för KWeatherCore',[
  'Hämta väderprognoser och varningar enkelt för valfri plats på jorden. Biblioteket erbjuder en högnivåabstraktion för väderrelaterade funktioner.',
  'Du kan hämta väder efter plats eller koordinat. Det går också att hämta varningar för ett land.',
  'Detta paket innehåller de arkitekturoberoende datafilerna för KWeatherCore.']),
 'libnotify-dev':('Skickar skrivbordsaviseringar till en aviseringstjänst (utvecklingsfiler)',[
  'Ett bibliotek som skickar skrivbordsaviseringar till en aviseringstjänst enligt specifikationen Desktop Notifications. Aviseringarna kan informera användaren om en händelse eller visa någon form av information utan att vara i vägen.',
  'Detta paket innehåller inkluderingsfilerna och det statiska biblioteket.'])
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
