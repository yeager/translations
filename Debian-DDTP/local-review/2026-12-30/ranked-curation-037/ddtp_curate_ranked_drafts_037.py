#!/usr/bin/env python3
"""Compare ranked drafts with the complete English descriptions."""
import json,re,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_autonomous_intake import write_json
root=Path(__file__).resolve().parent
qt='Qt är ett plattformsoberoende ramverk för C++-program. En av Qts främsta egenskaper är dess omfattande uppsättning widgetar som tillhandahåller grundläggande grafisk funktionalitet.'
efreet='Efreet är ett bibliotek som hjälper program att följa flera av Freedesktop.orgs standarder för ikoner, skrivbordsfiler och menyer. Därför implementerar det följande specifikationer:\n  - XDG Base Directory Specification\n  - Icon Theme Specification\n  - Desktop Entry Specification\n  - Desktop Menu Specification\n  - FDO URI Specification\n  - Shared Mime Info Specification\n  - Trash Specification'
T={
'libefreet-bin':('EFL-hjälpprogram för att skapa Efreet-datacachar',[
efreet,'Detta ingår i Enlightenment Foundation Libraries (EFL).',
'Detta paket tillhandahåller den D-Bus-aktiverade hjälpprogramfilen och den tillhörande tjänstefilen som används internt av libefreet.']),
'libefreet1a':('EFL-implementationer av Freedesktop.orgs specifikationer',[
efreet,'Detta ingår i Enlightenment Foundation Libraries (EFL).']),
'weechat-curses':('Snabb, lätt och utbyggbar chattklient – konsolklient',[
'WeeChat (Wee Enhanced Environment for Chat) är en snabb och lätt chattklient för många operativsystem. Allt kan göras med tangentbordet. Den kan anpassas och byggas ut med insticksmoduler och skript och har bland annat följande funktioner:\n  - inbyggt stöd för IRC-protokollet\n  - stöd för XMPP/Jabber med ett tilläggsskript\n  - smeknamnslista\n  - smart aktivitetslista\n  - horisontell och vertikal delning\n  - stöd för två teckenuppsättningar (avkodning och kodning)\n  - FIFO-rör för fjärrstyrning\n  - stöd för 256 färger\n  - stegvis textsökning\n  - dynamisk filtrering av buffertinnehåll\n  - skript i Perl, Python, Ruby, Lua, Tcl, Scheme och PHP\n  - skripthanterare\n  - stavningskontroll\n  - omfattande anpassnings- och utbyggnadsmöjligheter\n  - och mycket mer!',
'Detta paket innehåller konsolklienten (ncurses).']),
'iprange':('Optimerar ipset-mängder för iptables',[
'`iprange` är ett snabbt kommandoradsverktyg för att hantera mängder av IPv4- och IPv6-adresser. Det läser IP-adresser, CIDR-nät, intervall och värdnamn i valfri kombination, normaliserar dem till optimala mängder utan överlappningar och utför mängdoperationer (union, snitt, differens och komplement). Det kan också jämföra mängder i CSV-format, minska variationen av prefix för bättre brandväggsprestanda och skapa binär utdata för snabb återkonvertering.',
'För en miljon indatarader tar en sammanslagning mindre än en sekund.']),
'libmaven-file-management-java':('Mavens API för filhantering',[
'Maven är ett verktyg för hantering och förståelse av programvaruprojekt. Det bygger på ett projektobjekt (POM) och kan hantera ett projekts byggning, rapportering och dokumentation från en central informationskälla.',
'Mavens främsta mål är att hjälpa utvecklare att på kortast möjliga tid förstå hela läget i ett utvecklingsarbete. För att uppnå detta hanterar Maven flera områden:',
'  * Förenkla byggprocessen\n  * Tillhandahålla ett enhetligt byggsystem\n  * Tillhandahålla tillförlitlig projektinformation\n  * Ge riktlinjer för rekommenderade utvecklingsmetoder\n  * Möjliggöra smidig övergång till nya funktioner',
'Maven File Management API tillhandahåller ett API för att samla in filer från en angiven katalog med hjälp av flera regler för inkludering och uteslutning.']),
'libqt5opengl5-dev':('Qt 5 OpenGL-bibliotek – utvecklingsfiler',[
qt,'Detta paket innehåller utvecklingsfilerna som behövs för att bygga Qt 5-program med QtOpenGL-biblioteket.']),
'totem-plugins':('Insticksmoduler för mediespelaren Totem',[
'Totem är en enkel men funktionsrik mediespelare för GNOME som kan läsa många filformat.',
'Detta paket innehåller en uppsättning rekommenderade insticksmoduler för Totem:',
'  * Styr Totem med en infraröd fjärrkontroll\n  * Styr Totem med tangentbordets mediespelartangenter\n  * Visa filmegenskaper\n  * Inaktivera skärmsläckaren när en film spelas upp\n  * Hoppa till en angiven tidpunkt i filmen\n  * Ange frånvarostatus i snabbmeddelandeprogrammet när en film spelas upp\n  * Styr Totem med en mobiltelefon via Bluetooth\n  * Dela den aktuella spellistan via HTTP\n  * Sök efter, bläddra bland och spela upp videor från YouTube',
'Ytterligare insticksmoduler kan skrivas i C eller Python.']),
'libector1':('EFL:s stöd för vektorgrafik',[
'Ector tillhandahåller ett nytt bibliotek för bibehållen rendering som Evas använder för att tillhandahålla Evas_Object_VG. Det är ett nytt Evas_Object som tillhandahåller en scengraf för vektorgrafik enligt SVG-specifikationen. Om något beteende avviker från SVG-standarden betraktas det som ett fel. Evas_Object_VG tillhandahåller för närvarande tre objekttyper, former samt linjära och radiella toningar.',
'Detta ingår i Enlightenment Foundation Libraries (EFL).',
'Detta paket tillhandahåller biblioteket libector1.']),
'libjansson-dev':('C-bibliotek för kodning, avkodning och bearbetning av JSON – utvecklingsfiler',[
'Jansson är ett C-bibliotek för kodning, avkodning och bearbetning av JSON-data.',
'Det har följande egenskaper:\n  * Enkelt och intuitivt API och en enkel datamodell\n  * Omfattande dokumentation\n  * Inga beroenden till andra bibliotek\n  * Fullständigt Unicode-stöd (UTF-8)\n  * Omfattande testsvit',
'Detta paket innehåller utvecklingsfilerna för Jansson.']),
'qt6-qmltooling-plugins':('Qmltooling-insticksmoduler för Qt 6',[
qt,'Detta paket innehåller insticksmodulerna för qmltooling.']),
'libembryo1':('EFL-tolk för bytekod för SMALL-baserad abstrakt maskin (AMX)',[
'Embryo är ett litet bibliotek som är utformat för att tolka begränsade Small-program som kompilerats med den medföljande kompilatorn embryo_cc. Det är huvudsakligen en städad och mindre version av den ursprungliga abstrakta Small-maskinen. Kompilatorn är i stort sett oförändrad.',
'Se EFL-dokumentationen för en introduktion till SMALL. Mer information om PAWN, efterföljaren till SMALL, finns på\nhttps://www.compuphase.com/pawn/pawn.htm',
'Detta ingår i Enlightenment Foundation Libraries (EFL).']),
'libqt6quickvectorimage6':('Qt 6 Quick Vector Image-bibliotek',[
qt,'Detta paket innehåller stödbiblioteket för Qt Quick Vector Image.']),
'qml6-module-qtquick-vectorimage':('QML-modul för Qt 6 Quick Vector Image',[
qt,'Detta paket innehåller QML-modulen för Qt Quick Vector Image.']),
'qml6-module-qml':('QML-modul för Qt 6',[
qt,'Detta paket innehåller QML:s grundtyper.'])
}
T['nginx-extras']=('Nginx webb- och proxyserver – utökad version',[
'Nginx ("engine X") är en webb- och omvänd proxyserver med hög prestanda, skapad av Igor Sysoev. Den kan användas både som fristående webbserver och som proxy för att minska belastningen på bakomliggande HTTP- eller e-postservrar.',
'Detta metapaket tillhandahåller en version av nginx med standardmodulerna samt extra funktioner och moduler, exempelvis Perl-modulen som gör det möjligt att lägga till Perl i konfigurationsfiler.',
'STANDARDMODULER FÖR HTTP: Core, Access, Auth Basic, Auto Index, Browser, Empty GIF, FastCGI, Geo, Limit Connections, Limit Requests, Map, Memcached, Proxy, Referer, Rewrite, SCGI, Split Clients, UWSGI.',
'VALFRIA HTTP-MODULER: Addition, Auth Request, Charset, WebDAV, FLV, GeoIP, Gunzip, Gzip, Gzip Precompression, Headers, HTTP/2, Image Filter, Index, Log, MP4, Embedded Perl, Random Index, Real IP, Slice, Secure Link, SSI, SSL, SSL Preread, Stub Status, Substitution, Thread Pool, Upstream, User ID, XSLT.',
'VALFRIA E-POSTMODULER: Mail Core, Auth HTTP, Proxy, SSL, IMAP, POP3, SMTP.',
'VALFRIA STREAM-MODULER: Stream, GeoIP, GeoIP2',
'TREDJEPARTSMODULER: Auth PAM, Cache Purge, DAV Ext, Echo, Fancy Index, GeoIP2, Headers More, Embedded Lua, HTTP Substitutions, Nchan, Upload Progress, Upstream Fair Queue.'])
T['python3-falcon']=('Snabbt mikroramverk för att bygga moln-API:er – Python 3.x',[
'Falcon är ett Python-ramverk med hög prestanda för att bygga moln-API:er. Det uppmuntrar REST-arkitekturen och försöker göra så lite som möjligt med bibehållen effektivitet.',
'Till skillnad från andra Python-ramverk för webben blir Falcon inte en flaskhals för ditt API vid hög samtidighet. Många ramverk når sin gräns vid några tusen enkla "hello world"-begäranden per sekund, medan Falcon kan hantera betydligt fler på samma maskin.',
'Falcon är inte särskilt styrande. Ramverket överlåter många beslut och implementationsdetaljer åt dig.',
'Funktioner:\n  * Intuitiv dirigering via URI-mallar och resursklasser\n  * Enkel åtkomst till huvuden och meddelandekroppar via klasser för begäranden och svar\n  * Idiomatiska HTTP-felsvar via en praktisk basklass för undantag\n  * DRY-bearbetning av begäranden med globala, resurs- och metodspecifika krokar\n  * Snabba enhetstester med WSGI-hjälpfunktioner och mockobjekt\n  * 20 % högre hastighet när Cython är tillgängligt\n  * Stöd för Python 2.6, Python 2.7, PyPy och Python 3.3',
'Detta paket tillhandahåller modulen för Python 3.x.'])
def formatted(parts):
 out=[]
 for p in parts:
  lines=[]
  for line in p.splitlines():
   m=re.match(r'( +)([*+-]) (.*)',line)
   if m:
    lines.append(textwrap.fill(m[3],78,initial_indent=m[1]+m[2]+' ',subsequent_indent=' '*(len(m[1])+2),break_on_hyphens=False))
   else:lines.append(textwrap.fill(line,75,initial_indent=' ',subsequent_indent=' ',break_on_hyphens=False))
  out.append('\n'.join(lines))
 return '\n .\n'.join(out)
rows=[]
for r in json.loads((root/'DDTP-ranked-draft-review-input-037.json').read_text()):
 n=r['package']
 if n not in T:continue
 short,paras=T[n];long=formatted(paras)
 row={k:r[k] for k in ('package','popcon_rank','description_md5','description_id','original_short','original_long','source_sha256')}
 row.update(candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=True,
  live_source_checked=True,review_stage='yeager_local',advisory_only=True,
  review_note='Compared source paragraphs, lists, technical names and package functions; corrected Swedish wording.')
 validate(row)
 assert sha(row['original_short'],row['original_long'])==row['source_sha256']
 assert not structure_issues(row['original_long'],long),(n,structure_issues(row['original_long'],long))
 assert not issues(row),(n,issues(row))
 rows.append(row)
write_json(root/'DDTP-ranked-curated-037.json',rows)
print('Curated',len(rows))
