#!/usr/bin/env python3
"""Next ten exact-source advisory corrections; no automatic submission."""
import json
from pathlib import Path
from ddtp_correct_fallback_lists_001 import para,listing
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
ROOT=Path(__file__).resolve().parent

CORRECTIONS={
'libgnutls28-dev':('GNU TLS-biblioteket – utvecklingsfiler',[
 'GnuTLS är ett portabelt bibliotek som implementerar protokollen Transport Layer Security (TLS 1.0, 1.1, 1.2 och 1.3) och Datagram Transport Layer Security (DTLS 1.0 och 1.2).',
 ('GnuTLS har stöd för:',[
 'Validering av certifikatkedjor samt DANE och tillit vid första användningen.',
 'Online Certificate Status Protocol (OCSP).',
 'Metoder med publika nycklar, däribland RSA och elliptiska kurvor, samt metoder för lösenords- och nyckelautentisering såsom protokollen SRP och PSK.',
 'Alla starka krypteringsalgoritmer, däribland AES och Camellia.',
 'CPU-stödd kryptografi med instruktionsuppsättningarna VIA PadLock och AES-NI.',
 'HSM-enheter och kryptografiska token via PKCS #11.'],'-'),
 'Det här paketet innehåller utvecklingsfilerna för GnuTLS.']),
'geany':('snabb och lättviktig IDE',[
 'Geany är en liten och lättviktig integrerad utvecklingsmiljö (IDE). Den utvecklades för att vara liten och snabb och ha få beroenden till andra paket. Den använder endast verktygslådan GTK3, så GTK3-biblioteken för körning räcker för att använda Geany.',
 ('Geany har bland annat följande funktioner:',[
 'Syntaxmarkering','Kodkomplettering','Automatisk komplettering av konstruktioner som if, for och while samt XML och HTML','Tips om funktionsanrop','Kodvikning','Stöd för många filtyper, däribland C, Java, PHP, HTML, Python, Perl och Pascal','Symbollistor','Inbyggd terminalemulering'],'-')]),
'unhide':('forensiskt verktyg för att hitta dolda processer och portar',[
 'Unhide är ett forensiskt verktyg som hittar processer och TCP/UDP-portar som dolts av rootkit, Linuxkärnmoduler eller andra tekniker. Paketet innehåller två verktyg: unhide och unhide-tcp.',
 ('unhide hittar dolda processer med följande sex metoder:',[
 'Jämför utdata från /proc och /bin/ps',
 'Jämför information från /bin/ps med information som samlats in genom att gå igenom procfs',
 'Jämför information från /bin/ps med information från systemanrop (genomsökning av systemanrop)',
 'Söker igenom hela PID-rymden med råstyrka',
 'Söker baklänges och kontrollerar att alla trådar som ps visar också syns för kärnan (jämförelse av /bin/ps med /proc, genomgång av procfs och systemanrop)',
 'Jämför snabbt /proc, genomgång av procfs och systemanrop med utdata från /bin/ps']),
 'unhide-tcp hittar TCP/UDP-portar som lyssnar men inte visas av /bin/netstat genom att söka igenom alla tillgängliga TCP/UDP-portar med råstyrka.',
 'Paketet kan användas av rkhunter vid dess dagliga genomsökningar.',
 'Paketet är användbart både för nätverkssäkerhetskontroller och forensiska undersökningar.']),
'copyq':('Avancerad urklippshanterare med redigering och skriptstöd',[
 'CopyQ övervakar systemets urklipp och sparar innehållet på anpassade flikar. Sparat urklippsinnehåll kan senare kopieras och klistras in direkt i valfritt program.',
 ('Poster kan:',[
 'redigeras med den inbyggda eller en valfri textredigerare,','flyttas till andra flikar,','dras och släppas i program,','märkas med en tagg eller anteckning,','skickas till eller ändras av anpassade kommandon,','eller helt enkelt tas bort.']),
 ('Funktioner:',[
 'Stöd för Linux, Windows och OS X 10.9+','Lagring av text, HTML, bilder och andra anpassade format','Snabb bläddring och filtrering i urklippshistoriken','Sortering, skapande, redigering, borttagning, kopiering, inklistring samt dra och släpp av poster på flikar','Anteckningar och taggar för poster','Systemomfattande kortkommandon med anpassningsbara kommandon','Inklistring med kortkommando eller från aktivitetsfältet eller huvudfönstret','Helt anpassningsbart utseende','Avancerat kommandoradsgränssnitt och skriptstöd','Möjlighet att ignorera urklippsinnehåll från vissa fönster eller som innehåller viss text','Stöd för en enkel Vim-liknande redigerare och dess kortkommandon','Många fler funktioner'])]),
'mate-sensors-applet':('Visa avläsningar från hårdvarusensorer i MATE-panelen',[
 'MATE Sensors Applet är ett panelprogram för MATE som visar avläsningar från hårdvarusensorer, däribland temperatur, fläkthastighet och spänning.',
 ('Det kan samla in data från följande källor:',[
 'Termiska ACPI-zoner via Linuxkärnans ACPI-moduler','Linuxkärnans i2c-moduler','lm-sensors (libsensors)','Linuxkärnans i8k-modul (för bärbara Dell Inspiron-datorer)','Linuxkärnans ibm-acpi-modul','Linuxkärnans PowerPC-moduler therm_adt746x och therm_windtunnel','Linuxkärnans iMac G5 Windfarm-modul','Linuxkärnans Omnibook-modul','NVIDIA-grafikkort (med paketet mate-sensors-applet-nvidia)','Linuxkärnans sonypi-modul (för bärbara Sony Vaio-datorer)']),
 'Larm kan ställas in för varje sensor så att användaren meddelas när ett visst högt eller lågt värde nås. De kan också ställas in för att köra ett angivet kommando med bestämda återkommande intervall.']),
'cmus':('lättviktig ncurses-baserad ljudspelare',[
 'C* Music Player är en modulär och mycket anpassningsbar ljudspelare baserad på ncurses. Den har bland annat anpassningsbart färgschema, strömning av MP3 och Ogg, styrning via en UNIX-sockel, filter, sortering efter album och artister samt ett vi-liknande inställningsgränssnitt.',
 ('För närvarande stöds följande indataformat:',[
 'Ogg Vorbis','MP3 (med libmad)','FLAC','WAV','Moduler (med libmodplug)','Musepack','AAC','Windows Media Audio'],'-')]),
'libsoup-3.0-dev':('HTTP-bibliotek i C – utvecklingsfiler',[
 'Det var ursprungligen en del av en implementation av SOAP (Simple Object Access Protocol) kallad Soup, men SOAP-delarna och de övriga delarna har nu delats upp i separata paket.',
 'libsoup använder GLibs huvudloop och är utformat för att fungera väl med GTK+-program. Därmed kan GNOME-program kommunicera med HTTP-servrar över nätverket helt asynkront, på ett sätt som liknar GTK+:s programmeringsmodell. Ett synkront läge stöds också.',
 ('Funktioner:',[
 'Både asynkrona API:er (med GMainLoop och återanrop) och synkrona API:er','Automatisk cachelagring av anslutningar','SSL-stöd med GnuTLS','Stöd för proxyservrar, inklusive autentisering och SSL-tunnlar','Klientstöd för autentiseringsmetoderna Digest, NTLM och Basic','Serverstöd för autentiseringsmetoderna Digest och Basic','Grundläggande SOAP-stöd på klientsidan']),
 'Det här paketet innehåller utvecklingsfilerna.']),
'scrcpy':('Visa och styr Android-enheter',[
 'scrcpy speglar video och ljud från Android-enheter anslutna via USB eller TCP/IP och låter användaren styra dem med datorns tangentbord och mus. Det kräver varken rootbehörighet eller att en app installeras på enheten.',
 ('Funktioner:',[
 'Vidarebefordran av ljud (Android 11+)','Inspelning','Virtuell skärm','Spegling när Android-enhetens skärm är avstängd','Kopiering och inklistring i båda riktningarna','Justerbar kvalitet','Spegling av kameran (Android 12+)','Spegling som webbkamera via V4L2 (endast Linux)','Simulering av fysiskt tangentbord och fysisk mus (HID)','Stöd för spelkontroller','OTG-läge','Och mer …']),
 'Android-enheten måste ha minst API 21 (Android 5.0). Vidarebefordran av ljud stöds från API 30 (Android 11+). Se till att USB-felsökning är aktiverad på enheten.',
 'Paketet innehåller klientens binärfil (för skrivbordet). Serverns binärfil (för mobilen) hämtas direkt från uppströmsprojektet.']),
'codelite':('Kraftfull och lättviktig IDE',[
 ('CodeLite är en kraftfull och lättviktig integrerad utvecklingsmiljö (IDE) för främst C, C++, PHP och JavaScript. Funktioner:',[
 'Generellt stöd för kompilatorer','Inbyggt stöd för GDB','Databasbaserad kodkomplettering','Syntaxmarkering för C/C++, Java, Perl, XML, Makefile, Lua, diff-filer, PHP, JavaScript, Python, HTML och ASP','Kodvikning','Bokmärken','Sök och ersätt','Generator för doxygen-kommentarer'])]),
'boinc-manager':('GUI för att styra och övervaka BOINC-klienten',[
 'Berkeley Open Infrastructure for Network Computing (BOINC) är en programplattform för distribuerade beräkningar med frivilligt upplåtna datorresurser.',
 ('Det här paketet innehåller BOINC Manager, ett grafiskt verktyg för att övervaka och styra BOINC-kärnklienten. Det ger en detaljerad översikt över klientens tillstånd, bland annat:',[
 'anslutna projekt','pågående uppgifter','filöverföringar mellan klienten och projektservrarna','statistik över tilldelade poäng och diskanvändning för varje projekt','begränsningar av CPU-användningen']),
 'För att aktivt delta i ett BOINC-projekt krävs det rekommenderade paketet boinc-client på varje dator som bidrar, inte boinc-manager.']),
}
BOINC_TAIL='BOINC Manager har två lägen: enkel vy, som bara visar den viktigaste informationen, och avancerad vy, där all information och alla reglage är tillgängliga.'

def build():
 rows={r['package']:r for r in json.loads((ROOT/'DDTP-fallback-structured-advisory-002.json').read_text())}
 result=[]
 for name,(short,sections) in CORRECTIONS.items():
  row=rows[name]
  parts=[listing(*s) if isinstance(s,tuple) else para(s) for s in sections]
  if name=='boinc-manager':
   parts[1]+='\n'+para(BOINC_TAIL)
  long='\n .\n'.join(parts)
  issues=structure_issues(row['original_long'],long)
  if issues:raise ValueError(f'{name}: {issues}')
  item=dict(row,local_short=short,local_paragraphs=parts,candidate_short=short,
   candidate_long=long,structured_candidate_long=long,
   structured_source_sha256=row['source_sha256'],structured_candidate_sha256=sha(short,long),
   language_checked=True,second_pass_checked=False,advisory_only=True,
   provenance='manual English-Swedish correction of exact signed fallback; independent review pending')
  result.append(item)
 return result

if __name__=='__main__':
 out=ROOT/'DDTP-fallback-structured-reviewed-002-v4.json'
 rows=build()
 out.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 print(out,len(rows))
