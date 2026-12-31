#!/usr/bin/env python3
"""Stage source-compared corrections for live workbench descriptions."""
import fcntl,json,textwrap,time
from ddtp_workbench_semantic_stage import ROOT,LOG,EVIDENCE,complete_records,stage,source_held
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import verify_description,validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

TEXT={
 'libbasicusageenvironment2':('Bibliotek för RTSP-strömning av multimedia (klassen BasicUsageEnvironment)',[
  'Strömningskoden på live555.com är en uppsättning C++-bibliotek för multimedieströmning med öppna standardprotokoll (RTP/RTCP, RTSP, SIP). Biblioteken kan användas för att bygga program som strömmar, tar emot och bearbetar MPEG-, H.263+- eller JPEG-video och flera ljudkodekar. De kan enkelt utökas med stöd för fler kodekar. De kan också användas för att bygga enkla klienter och servrar för RTSP (Real Time Streaming Protocol) eller SIP (Session Initiation Protocol).',
  'Detta paket innehåller biblioteket BasicUsageEnvironment som definierar en konkret implementation (underklasser) av klasserna ”UsageEnvironment” för enkla konsolprogram. Läshändelser och fördröjda operationer hanteras med en select()-loop.']),
 'calligrasheets-data':('Datafiler för kalkylprogrammet Sheets',[
  'Detta paket innehåller arkitekturoberoende datafiler för Sheets, kalkylprogrammet som ingår i Calligra Suite.',
  'Se paketet calligrasheets för mer information.',
  'Detta paket är en del av Calligra Suite.']),
 'fonts-povray':('Typsnitt för POV-Ray (3D-renderare med strålspårning)',[
  'POV-Ray är en fullfjädrad strålspårare. Strålspårare simulerar objekt och ljuskällor i verkligheten för att beräkna fotorealistiska, datorgenererade bilder. Strålspårningens natur gör processen ganska processorintensiv, vilket ger mer realistiska bilder än realtidsrendering. I POV-Ray kan du till exempel modellera ett glasprisma och se ett spektrum i den resulterande bilden.',
  'POV-Ray är i sig ett kommandoradsverktyg som tar emot scenbeskrivningar skrivna på ett särskilt, lättbegripligt språk och skapar strålspårade bilder eller bildsekvenser för animationer. Du kan skriva scenbeskrivningarna för hand eller använda externa verktyg för att generera hela eller delar av scenen.',
  'Detta paket innehåller typsnitten som följer med povray.']),
 'gambas3-gb-net':('Nätverkskomponent för Gambas',[
  'Gambas är en fri utvecklingsmiljö som bygger på en Basic-tolk med objekttillägg, ungefär som Visual Basic(tm), men det är ingen klon.',
  'Detta paket låter dig använda TCP/IP- och UDP-socklar och komma åt seriella portar.']),
 'gnome-shell-extension-kimpanel':('KDE Kimpanel-protokollstillägg för GNOME Shell',[
  'Tillägget Kimpanel implementerar KDE:s Kimpanel-protokoll under GNOME för att ge inmatningsmetoden fcitx ett enhetligt gränssnitt i GNOME Shell.',
  'Det tillhandahåller ett inbyggt popupfönster för ordlistning i inmatningsmetoden och en användarvänlig ikon av meddelandefältstyp för interaktion med fcitx.']),
 'libapache2-mod-tile':('Apache-modul för att leverera kartplattor skapade av renderd',[
  'mod_tile är ett system för att leverera rasterplattor, till exempel till en interaktiv karta. Det kombinerar effektiv cachelagring med dynamisk rendering vid behov. Tack vare den dynamiska renderingen behöver bara en liten del av alla plattor lagras på disk, vilket minskar resursbehovet. Cachestrategin ger samtidigt hög prestanda och kan hantera flera tusen förfrågningar per sekund.',
  'mod_tile skrevs ursprungligen för att leverera plattorna till huvudkartan i OpenStreetMap (Mapnik-lagret), men används numera på en rad olika servrar som tillhandahåller kartor baserade på OpenStreetMap-data.',
  'Detta paket innehåller Apache-modulen som tar emot förfrågningar om kartplattor och besvarar dem med plattor lagrade på disk eller begär att en renderd-instans skapar dem.']),
 'libjsyntaxpane-java':('Java EditorPane med stöd för syntaxfärgläggning',[
  'JSyntaxPane erbjuder ett mycket enkelt sätt att hantera grundläggande syntaxfärgläggning och redigering för olika språk i Java Swing-program och kan nu också konfigureras enkelt.',
  'Som standard stöds Java, JavaScript, Properties, Groovy, C, C++, XML, SQL, Ruby och Python.']),
 'ruby-sass':('Föråldrad CSS-kompilator – använd sassc eller ruby-sassc i stället',[
  'Sass är en utökning av CSS3 som lägger till nästlade regler, variabler, mixins, selektorarv och mer.',
  'Sass översätts till välformaterad standard-CSS med kommandoradsverktyget eller ett insticksprogram för ett webbramverk.',
  'Ruby Sass bör inte längre användas och kommer inte längre att utvecklas aktivt. Använd sassc eller ruby-sassc i stället.']),
 'lua-dbi-common':('DBI-bibliotek för Lua – gemensamma filer',[
  'Lua DBI är ett biblioteksgränssnitt för databaser i Lua. Det tillhandahåller ett API som är oberoende av relationsdatabashanteraren för att hantera databasoperationer. LuaDBI stöder även handtag för förberedda satser, platshållare och bindningsparametrar för alla databasoperationer.',
  'Detta paket innehåller filer som är gemensamma för alla bakändar.',
  'Lua DBI är ett bättre alternativ till lua-sql eftersom det stöder förberedda satser.']),
 'node-co':('Asynkront kontrollflöde med generatorer',[
  'Generatorbaserat kontrollflöde för Node.js och webbläsaren med hjälp av löften (promises), vilket gör det möjligt att skriva icke-blockerande kod på ett smidigt sätt.',
  'Node.js är en händelsebaserad JavaScript-motor för serversidan.'])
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
