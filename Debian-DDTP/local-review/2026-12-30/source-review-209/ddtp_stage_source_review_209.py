#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 209."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-209.json'
SOURCE_HASH='5b8b3266411b100085b0123bb4bcaf517428e8fd5be819241171d8367886d72c'
# Short text, paragraph translations, and the source comparison.
REVIEW={
 'a2d': (
  'portal från APRS till DAPNET',
  ['Portalen fungerar som en brygga mellan APRS (Automatic Packet Reporting System) och plattformen DAPNET (Decentralized Amateur Paging Network). Den låter APRS-användare vidarebefordra sina APRS-meddelanden och larm till sina DAPNET-sökare. Integrationen möjliggör sömlös kommunikation mellan två skilda radiokommunikationssystem och ökar räckvidden och tillgängligheten för viktig information till amatörradioentusiaster.'],
  'APRS, DAPNET, meddelanden, larm och personsökare återges med systemens fullständiga namn.'),
 'r-cran-sna': (
  'verktyg för analys av sociala nätverk',
  ['En samling verktyg för analys av sociala nätverk, inklusive index på nod- och grafnivå, metoder för strukturella avstånd och kovarians, identifiering av strukturell ekvivalens, nätverksregression, generering av slumpmässiga grafer och visualisering av nätverk i 2D och 3D.'],
  'Samtliga analysmetoder och visualiseringsdimensioner återges.'),
 'r-cran-splines2': (
  'splinefunktioner och klasser för regression i GNU R',
  ['Konstruerar B-splines och deras integraler, monotona splines (M-splines) och deras integraler (I-splines), konvexa splines (C-splines) och deras derivator av angiven ordning. Styckvis konstanta basfunktioner tillåts för B-splines och M-splines. Se De Boor (1978) <doi:10.1002/zamm.19800600129>, Ramsay (1988) <doi:10.1214/sss/1177012761> och Meyer (2008) <doi:10.1214/08-AOAS167> för mer information.'],
  'Splinefamiljer, integraler, derivator och samtliga DOI-identifierare återges.'),
 'r-cran-whoami': (
  'användarnamn, fullständigt namn och e-postadress i GNU R',
  ['Slår upp den aktuella användarens användarnamn, fullständiga namn, e-postadress och GitHub-användarnamn med hjälp av olika källor för system- och konfigurationsinformation.'],
  'Samtliga fyra användaruppgifter och informationskällorna återges.'),
 'firefox-esr-l10n-be': (
  'belarusiskt språkpaket för Firefox ESR',
  ['Firefox ESR är en kraftfull, utbyggbar webbläsare med stöd för modern webbapplikationsteknik.',
   'Detta paket innehåller lokaliseringen av Firefox ESR till belarusiska.'],
  'Belarusiska och Firefox ESR återges.'),
 'firefox-esr-l10n-id': (
  'indonesiskt språkpaket för Firefox ESR',
  ['Firefox ESR är en kraftfull, utbyggbar webbläsare med stöd för modern webbapplikationsteknik.',
   'Detta paket innehåller lokaliseringen av Firefox ESR till indonesiska.'],
  'Indonesiska och Firefox ESR återges.'),
 'firefox-esr-l10n-mk': (
  'makedonskt språkpaket för Firefox ESR',
  ['Firefox ESR är en kraftfull, utbyggbar webbläsare med stöd för modern webbapplikationsteknik.',
   'Detta paket innehåller lokaliseringen av Firefox ESR till makedonska.'],
  'Makedonska och Firefox ESR återges.'),
 'cmus-plugin-ffmpeg': (
  'lättviktig ljudspelare för ncurses (FFmpeg-insticksmodul)',
  ['C* Music Player är en modulär och mycket konfigurerbar ncurses-baserad ljudspelare. Funktionerna omfattar konfigurerbara färgscheman, strömning av MP3 och Ogg, styrning via en UNIX-sockel, filter, sortering efter album och artister samt ett vi-liknande konfigurationsgränssnitt.',
   'Detta paket lägger till stöd för FFmpeg i C* Music Player.'],
  'Ljudformat, Unix-sockel, sortering och vi-gränssnitt återges.'),
 'libidzebra-2.0-mod-dom': (
  'IDZebra-filter för dom (intern XML-DOM-modell med XSLT)',
  ['IDZebra är en högpresterande, allmänt användbar motor för indexering och hämtning av strukturerad text. Den läser strukturerade poster i olika indataformat, exempelvis e-post, XML och MARC, och ger åtkomst till dem via exakta booleska sökuttryck och fritextfrågor rangordnade efter relevans.',
   'Detta paket innehåller dom-filtret, som använder libxslt för att med XSLT omvandla XML-poster till XML-poster som kan indexeras. Det kan läsa och indexera alla binära MARC-syntaxer och ersätter därför alvis och familjen av grs-filter.'],
  'DOM, XSLT, libxslt, MARC och ersatta filter återges.'),
 'f3d': (
  'snabb och minimalistisk 3D-visare',
  ['F3D stöder många filformat för allt från digitalt innehåll till vetenskapliga datamängder, däribland glTF, stl, ply och obj. Det kan visa animationer och har många renderingsalternativ, inklusive fysikbaserad rendering i realtid och Monte Carlo-baserad strålspårning längs banor.'],
  'Filformat, animationer och renderingsmetoder återges.'),
 'libidzebra-2.0-mod-grs-regx': (
  'IDZebra-filter för grs.regx och grs.tcl',
  ['IDZebra är en högpresterande, allmänt användbar motor för indexering och hämtning av strukturerad text. Den läser strukturerade poster i olika indataformat, exempelvis e-post, XML och MARC, och ger åtkomst till dem via exakta booleska sökuttryck och fritextfrågor rangordnade efter relevans.',
   'Detta paket innehåller filtren grs.regx och grs.tcl.'],
  'Söktyper, indataformat och filternamn återges.'),
 'fonts-ecolier-court': (
  'skrivstilstypsnitt med små underhäng',
  ['Detta paket tillhandahåller ett skrivstilstypsnitt som täcker det grundläggande latinska teckenområdet och efterliknar skrift med bläck och dopppenna. Den här versionen har små underhäng. Sådana typsnitt används ofta i undervisningen.'],
  'Teckenområde, pennstil, underhäng och användning i undervisning återges.'),
 'libidzebra-2.0-mod-text': (
  'IDZebra-filter för text',
  ['IDZebra är en högpresterande, allmänt användbar motor för indexering och hämtning av strukturerad text. Den läser strukturerade poster i olika indataformat, exempelvis e-post, XML och MARC, och ger åtkomst till dem via exakta booleska sökuttryck och fritextfrågor rangordnade efter relevans.',
   'Detta paket innehåller ett mycket enkelt textfilter som indexerar alla token i enkel text.'],
  'Indexering, söktyper och textfiltrets funktion återges.'),
 'help2man': (
  'automatisk generator för manualsidor',
  ['Program för att skapa enkla manualsidor från utdata från andra programs --help och --version.',
   'Eftersom det mesta av GNU-dokumentationen nu finns i infoformat kan detta skapa en platshållarsida som pekar på den dokumentationen och samtidigt ger viss användbar information.'],
  'Alternativen --help och --version samt hänvisningen till infoformatet är bevarade.'),
}
def main():
 if hashlib.sha256(SOURCE.read_bytes()).hexdigest()!=SOURCE_HASH:
  raise ValueError('Reviewed snapshot changed')
 with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  staged={r['package'] for r in json.loads((ROOT/'DDTP-separate-language-reviews.json').read_text())}
  jobs=[]
  for raw in json.loads(SOURCE.read_text()):
   name=raw['package']
   if name not in REVIEW or name in staged:continue
   short,paragraphs,note=REVIEW[name]
   row=draft(dict(raw,local_short=short,local_paragraphs=paragraphs))
   if not row:
    print(name,'held by draft checks',flush=True)
    continue
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
      item=row,status='compared',protocol='local-assistant-source-v1',
      manual_note='Assistentens direkta källjämförelse. '+note,
      compared_at=time.time(),timestamp=time.time())
   jobs.append((row,entry))
  if jobs:
   stage(jobs)
   for _,entry in jobs:append(entry)
  print('Source-compared candidates processed',len(jobs),flush=True)

if __name__=='__main__':main()
