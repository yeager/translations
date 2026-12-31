#!/usr/bin/env python3
"""Stage source-compared corrections for live workbench descriptions."""
import fcntl,json,textwrap,time
from ddtp_workbench_semantic_stage import ROOT,LOG,EVIDENCE,complete_records,stage,source_held
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import verify_description,validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

TEXT={
 'libghc-blaze-markup-dev':('Mycket snabbt bibliotek med kombinatorer för märkspråk',[
  'Kärnmoduler för ett mycket snabbt bibliotek med kombinatorer för märkspråk i programmeringsspråket Haskell. Modulen Text.Blaze är en bra utgångspunkt, liksom handledningen på http://jaspervdj.be/blaze/tutorial.html.',
  'Detta paket tillhandahåller ett bibliotek för programmeringsspråket Haskell. Se http://www.haskell.org/ för mer information om Haskell.']),
 'libopencryptoki0':('PKCS#11-implementation (bibliotek)',[
  'openCryptoki är en implementation av standarden PKCS#11 Cryptographic Token Interface. Det innehåller drivrutiner och bibliotek som möjliggör användning av IBM:s kryptografiska maskinvara, exempelvis kryptografiska enheter för Trusted Computing Platform (TPM), samt en programvarutoken för testning.',
  'Detta paket innehåller biblioteket.']),
 'librime-bin':('Rime Input Method Engine – verktyg',[
  'RIME är en akronym för Rime Input Method Engine.',
  'RIME är en lätt och utbyggbar motor för inmatningsmetoder som stöder olika inmatningsscheman, däribland teckenbaserade och romaniseringsbaserade metoder samt metoder för kinesiska dialekter. Den kan sätta samman fraser och meningar intelligent och ge mycket exakt traditionell kinesisk text. RIME:s plattformsoberoende kärnbibliotek är skrivet i C++ och kan fungera enhetligt på olika plattformar med operativsystemsspecifika omslag.',
  'Detta paket tillhandahåller RIME:s körbara verktyg.']),
 'repowerd':('Strömtjänst som övervakar och styr systemets strömtillstånd (demon)',[
  'Denna demon övervakar och styr systemets strömtillstånd för Lomiri Operating Environment. Den tillhandahåller ett D-Bus-gränssnitt som systemtjänster kan använda för att begära ett strömtillstånd, vilket i praktiken låter tjänster blockera viloläge.',
  'Detta paket innehåller själva demonen repowerd.']),
 'libghc-data-fix-dev':('Fixpunktstyper',[
  'Fixpunktstyper och rekursionsscheman. Om du definierar ditt abstrakta syntaxträd som en fixpunktstyp får du viknings- och uppvikningsoperationer på köpet.',
  'Detta paket tillhandahåller ett bibliotek för programmeringsspråket Haskell. Se http://www.haskell.org/ för mer information om Haskell.']),
 'libghc-time-compat-dev':('Kompatibilitet med old-time för paketet time',[
  'Detta paket tillhandahåller ett kompatibilitetslager för paketet old-time åt det ”nya” paketet time.',
  'Detta paket tillhandahåller ett bibliotek för programmeringsspråket Haskell. Se http://www.haskell.org/ för mer information om Haskell.']),
 'supercollider-common':('Gemensamma filer för SuperCollider',[
  'SuperCollider är en miljö och ett programmeringsspråk för ljudsyntes i realtid och algoritmisk komposition. Det tillhandahåller ett tolkat objektorienterat språk som fungerar som nätverksklient till en modern server för ljudsyntes i realtid.',
  'Detta paket innehåller de arkitekturoberoende filerna för SuperCollider.'])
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
