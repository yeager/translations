#!/usr/bin/env python3
"""Stage source-compared corrections for live workbench descriptions."""
import fcntl,json,textwrap,time
from ddtp_workbench_semantic_stage import ROOT,LOG,EVIDENCE,complete_records,stage,source_held
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import verify_description,validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

TEXT={
 'glslang-dev':('Gränssnitt och validerare för OpenGL/ES-skuggprogram – utvecklingsfiler',[
  'glslang är det officiella referensgränssnittet för kompilering av skuggningsspråken OpenGL ES och OpenGL. Det tolkar specifikationerna för dessa språk strikt.',
  'Detta paket innehåller utvecklingsfiler.']),
 'libghc-contravariant-dev':('Kontravarianta funktorer',[
  'Detta paket tillhandahåller en typklass för kontravarianta funktorer, alltså sådana som har metoden contramap :: (a -> b) -> f b -> f a.',
  'Detta paket tillhandahåller ett bibliotek för programmeringsspråket Haskell. Se http://www.haskell.org/ för mer information om Haskell.']),
 'dovecot-flatcurve':('Säker POP3/IMAP-server – stöd för Flatcurve',[
  'Dovecot är en e-postserver med säkerhet och mycket hög tillförlitlighet som främsta mål. Den lägger stor vikt vid att hantera alla feltillstånd och kontrollera att alla data är giltiga, vilket gör den nästan omöjlig att krascha. Den stöder mbox/Maildir och sina egna format dbox/mdbox och är även snabb, utbyggbar och portabel.',
  'Detta paket tillhandahåller Flatcurve-stöd för fulltextsökning i Dovecot.']),
 'gpg-sq':('OpenPGP-verktyg för kommandoraden liknande gpg',[
  'gpg-sq är Sequoias alternativa implementation av ett verktyg som följer GnuPG:s kommandoradsgränssnitt. Det kan ersätta projektet GnuPG:s gpg direkt men har inte alla funktioner.',
  'Det implementerar för närvarande en vanlig delmängd av kommandona för att skapa och verifiera signaturer, kryptera och dekryptera, lista nycklar samt några övriga kommandon.',
  'Stödet för tillitsmodeller är begränsat. För närvarande finns modellerna web-of-trust och always-trust implementerade (som --pgp respektive --always).',
  'Verktyget tillhandahålls av Sequoia-projektet via craten sequoia-chameleon-gnupg.']),
 'libdisasm0':('Disassembleringsbibliotek för x86-kod',[
  'Libdisasm är en disassemblerare för objektkod som är kompatibel med Intel x86. Det kompileras som delat och statiskt bibliotek på Linux, FreeBSD och Win32. Den centrala disassembleringsmotorn finns i filer med prefixet ”i386” och delas med x86 ARCH-utökningen för disassembleraren bastard.']),
 'libcalendar-ocaml':('OCaml-bibliotek för datum- och tidsoperationer (körning)',[
  'OCaml-bibliotek som implementerar vanliga datum- och tidsoperationer med stöd för tidszoner och formaterad utskrift.',
  'Detta paket innehåller de delade körbiblioteken.']),
 'libfastdoubleparser-java':('Tolkar för värden av typerna double, float, BigDecimal och BigInteger',[
  'Detta är en portning till Java av Daniel Lemires projekt fast_float.',
  'Projektet tillhandahåller tolkar för värden av typerna double, float, BigDecimal och BigInteger. Tolkarna för double och float är optimerade för hög hastighet för de vanligaste indata. Tolkarna för BigDecimal och BigInteger är optimerade för hög hastighet för alla indata.',
  'Koden i projektet innehåller optimerade versioner för större Java-versioner, utgivna i en enda flerversions-JAR som även innehåller alla de nämnda versionerna.',
  'Detta paket innehåller Java-biblioteket.'])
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
