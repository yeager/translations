#!/usr/bin/env python3
"""Stage source-compared corrections for live workbench descriptions."""
import fcntl,json,textwrap,time
from ddtp_workbench_semantic_stage import ROOT,LOG,EVIDENCE,complete_records,stage,source_held
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import verify_description,validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

TEXT={
 'mate-netbook-common':('MATE-verktyg för netbookdatorer (gemensamma filer)',[
  'MATE-verktygen för netbookdatorer består av en panelapplet och en bakgrundstjänst som maximerar fönster och flyttar deras titlar till panelen.',
  'Dessa verktyg rekommenderas för netbookdatorer och liknande enheter med skärmar med låg upplösning.',
  'Detta paket innehåller de arkitekturoberoende filerna.']),
 'povray':('Strålspårare för beständigt synintryck (3D-renderare)',[
  'POV-Ray är en fullfjädrad strålspårare. Strålspårare simulerar objekt och ljuskällor i verkligheten för att beräkna fotorealistiska, datorgenererade bilder. Strålspårningens natur gör processen ganska processorintensiv, vilket ger mer realistiska bilder än realtidsrendering. I POV-Ray kan du till exempel modellera ett glasprisma och se ett spektrum i den resulterande bilden.',
  'POV-Ray är i sig ett kommandoradsverktyg som tar emot scenbeskrivningar skrivna på ett särskilt, lättbegripligt språk och skapar strålspårade bilder eller bildsekvenser för animationer. Du kan skriva scenbeskrivningarna för hand eller använda externa verktyg för att generera hela eller delar av scenen.',
  'Utöver detta paket rekommenderas starkt povray-includes.']),
 'libdrumstick-rt-backends':('Bakändar för MIDI-in- och utmatning i realtid',[
  'Detta bibliotek är ett C++-omslag kring sekvenseringsgränssnittet i ALSA-biblioteket och använder Qt6-objekt, idiom och stil. ALSA-sekvenseraren ger programvarustöd för MIDI-teknik i Linux. Kompletterande klasser för behandling av RMI- och WRK-filer ingår också.',
  'Detta paket innehåller bakändarna för MIDI-in- och utmatning i realtid.']),
 'libghc-semigroupoids-dev':('Haskell 98-semigroupoider – kategori utan identitet',[
  'En semigroupoid är en kategori utan krav på identitetspilar för varje objekt i kategorin.',
  'När man arbetar med comonader har man ofta delen <*> av en Applicative men saknar pure. Detta fångades i Uustalus och Venes ”Essence of Dataflow Programming” i form av klassen ComonadZip innan Applicative fanns. Apply ger en svagare invariant, men för de comonader som används för dataflödesprogrammering (i paketet streams) bevaras denna invariant. Sammansättning av applicativa funktioner bildar en semigroupoid.',
  'Detta paket tillhandahåller ett bibliotek för programmeringsspråket Haskell. Se http://www.haskell.org/ för mer information om Haskell.']),
 'libglew-common-dev':('OpenGL Extension Wrangler – gemensamma filer',[
  'OpenGL Extension Wrangler, förkortat GLEW, är ett bibliotek som initierar OpenGL-tillägg på ett portabelt och enkelt sätt. När programmet har initierat biblioteket och kontrollerat vilka tillägg som är tillgängliga kan det säkert anropa de ingångspunkter som tilläggen definierar. GLEW stöder för närvarande nästan alla tillägg i OpenGL:s tilläggsregister (http://www.opengl.org/registry).',
  'Detta paket innehåller utvecklingsdokumentationen och de nödvändiga headerfilerna.'])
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
