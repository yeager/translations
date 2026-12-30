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
T={
'git-svn':('Snabbt, skalbart och distribuerat versionshanteringssystem – SVN-stöd',[
'Git är ett populärt versionshanteringssystem som utformats för att snabbt och effektivt hantera mycket stora projekt. Det används av många framstående projekt med öppen källkod, framför allt Linuxkärnan.',
'Git hör till kategorin distribuerade verktyg för källkodshantering. Varje arbetskatalog i Git är ett fullständigt arkiv med fullständiga möjligheter att följa revisioner och är oberoende av nätverksåtkomst och centrala servrar.',
'Detta paket tillhandahåller verktyg för samarbete med Subversion-arkiv och för import av utvecklingshistorik från SVN.']),
'ddcui':('Grafiskt gränssnitt för ddcutil',[
'Detta paket tillhandahåller ett grafiskt användargränssnitt för ddcutil.',
'ddcutil kommunicerar med bildskärmar som implementerar MCCS (Monitor Control Command Set). Normalt sker kommunikationen via DDC/CI-protokollet på I2C-bussen. Alternativt kan den ske via USB enligt USB Monitor Control Class Specification.']),
'node-ua-parser-js':('Lätt JavaScript-baserad tolk för user-agent-strängar',[
'Biblioteket syftar till att identifiera exakt typ av webbläsare, layoutmotor, operativsystem, processorarkitektur och enhetstyp eller modell enbart utifrån en user-agent-sträng. Det tar relativt lite plats, omkring 11 KB i minifierad form och 4 KB med gzip.',
'Node.js är en händelsebaserad JavaScript-motor för serversidan.']),
'libwagon-http-java':('Abstraktion för artefakttransport i Maven – HTTP-leverantörer',[
'Wagon-projektet definierar ett enkelt API för att överföra resurser (artefakter) till och från arkiv. Ordet arkiv används här i den betydelse som är vanlig i Maven och avser en lagringsplats för artefakter. Det används också för att distribuera Mavens genererade webbplats till en server.',
'Wagon definierar ett enhetligt API och har för närvarande följande leverantörer:\n  * File\n  * HTTP\n  * HTTP lightweight\n  * FTP\n  * SSH/SCP\n  * WebDAV',
'Detta paket innehåller biblioteken wagon-http-*.']),
'r-cran-modeldata':('Datamängder för modellexempel',[
'Detta paket innehåller datamängder som används för att demonstrera eller testa modellrelaterade paket.']),
'r-cran-modeltools':('Verktyg och klasser för statistiska modeller',[
'En samling verktyg för att hantera statistiska modeller. Funktionaliteten är experimentell och användargränssnittet kommer sannolikt att ändras i framtiden.',
'Dokumentationen är ganska knapphändig, men paketen coin och party har några fungerande exempel. Om du tycker att de implementerade idéerna är intressanta vill vi gärna diskutera förslaget. Bidrag är mycket välkomna!']),
'sabnzbdplus':('Webbaserad binär nyhetsläsare med stöd för NZB',[
'SABnzbd+ är ett webbaserat program skrivet i Python för att hämta binära inlägg från Usenet. Det stöder det populära NZB-formatet. Det webbaserade gränssnittet är lätt att använda och helt anpassningsbart. Avancerade inbyggda efterbehandlingsfunktioner förenklar hämtningen, bland annat genom att automatiskt verifiera, reparera, extrahera och städa upp hämtade inlägg.',
'Flera servrar och säkra anslutningar (SSL) stöds, liksom IPv6, schemaläggning, pausning och återupptagning av hämtningar, köhantering, RSS-flöden, automatisk sortering, hämtningshistorik, e-postaviseringar och egna skript för efterbehandling. Ett omfattande API låter tredjepartsprogram kommunicera med programmet.',
'Detta paket innehåller själva programmet och alla gränssnittsmallar.']),
'shortwave':('Lyssna på internetradio',[
'Shortwave är en internetradiospelare som ger åtkomst till en stationsdatabas med över 30 000 stationer. Det går också att spara favoritstationer och hämta enskilda spår. Dessutom har Shortwave en minispelare.',
'Shortwave är ett program i GNOME Circle.']),
'libdumbnet1':('Enkelt, portabelt nätverksbibliotek – delat bibliotek',[
'libdumbnet tillhandahåller ett förenklat och portabelt gränssnitt till flera nätverksfunktioner på låg nivå, däribland:\n  * hantering av nätverksadresser\n  * uppslagning och hantering av kärnans arp(4)-cache och route(4)-tabell\n  * nätverksbrandväggar (IP filter, ipfw, ipchains, pdf med flera)\n  * uppslagning och hantering av nätverksgränssnitt\n  * sändning av råa IP-paket och Ethernet-ramar',
'libdumbnet kallas libdnet i andra distributioner, men i Debian fick det ett nytt namn för att undvika förväxling med det äldre DECnet-biblioteket libdnet.',
'Detta paket innehåller det delade biblioteket.']),
'scons':('Ersättning för make',[
'SCons är en ersättning för make med flera utökade funktioner, såsom automatisk generering av beroenden och inbyggd cache för kompilering. SCons regeluppsättningar är Python-skript, så utöver de funktioner som SCons självt erbjuder kan du använda hela Pythons kraft för att styra kompileringen.']),
'gpsbabel':('Konvertering av GPS-filer samt överföring till och från GPS-enheter',[
'GPSBabel konverterar waypoints, spår och rutter mellan format. Det kan vara vanliga kartformat som Delorme och Streets and Trips eller seriell överföring till och från GPS-enheter från exempelvis Garmin och Magellan.',
'GPSBabel stöder dussintals dataformat och är användbart för exempelvis geocaching, kartläggning och överföring mellan olika GPS-enheter. Bland de format som stöds finns flera GPS-enheter via seriell anslutning, olika kartprogram för handdatorer och olika geocachingformat.',
'GPSBabel stöder bland annat följande format:',
'Format omfattar CSV, Custom CSV DNA, EasyGPS Binary, Fugawi, Garmin via seriell anslutning, Geocaching.com loc, GPSDrive, GPX, Holux, IGC, Magellan via seriell anslutning, Magellan SD, Mapopolis.Com Mapconverter, Mapsource, Maptech, Microsoft Streets and Trips, NIMA/GNIS Geographic Names, NMEA-meningar, OziExplorer, tabbseparerade data, Topo by National Geographic och xcsv.']),
'ktimer':('Nedräkningstimer',[
'KTimer är en nedräkningstimer som kör kommandon efter en fördröjning. Nedräkningen kan pausas eller ställas in för att upprepas kontinuerligt.',
'Detta paket ingår i verktygsmodulen för KDE SC.']),
'network-manager-openvpn-gnome':('Nätverkshanteringsramverk – grafisk GNOME-miljö för OpenVPN',[
'NetworkManager är en nätverkstjänst i systemet som hanterar nätverksenheter och anslutningar och försöker hålla nätverket anslutet när det är tillgängligt. Det hanterar Ethernet, Wi-Fi, mobilt bredband (WWAN) och PPPoE samt tillhandahåller VPN-integrering med flera olika VPN-tjänster.',
'Detta paket innehåller GNOME-delarna av NetworkManagers OpenVPN-insticksmodul.']),
'strongswan-nm':('strongSwan-insticksmodul för samverkan med NetworkManager',[
'VPN-sviten strongSwan använder den inbyggda IPsec-stacken i standardkärnan för Linux och IKEv2-protokollet för att upprätta anslutningar.',
'Denna insticksmodul tillhandahåller ett gränssnitt som låter NetworkManager konfigurera och styra IKEv2-demonen direkt via D-Bus. Den är utformad för att fungera tillsammans med paketet network-manager-strongswan och ger ett enkelt grafiskt gränssnitt för att konfigurera IPsec-baserade VPN.']),
'lhasa':('Uppackare för lzh-arkiv',[
'Lhasa lha är ett verktyg för att tolka LHA-arkiv (.lzh) och en fri ersättning för Unix-verktyget LHA.',
'För närvarande går det endast att läsa från, det vill säga packa upp, arkiv. Skapande (komprimering) av LHA-arkiv kan tillkomma i framtida versioner. Målet är att vara kompatibel med så många varianter av LHA-formatet som möjligt, inklusive LArc (.lzs) och PMarc (.pma).',
'Kommandoradsverktyget strävar efter att vara gränssnittskompatibelt med det ofria Unix-verktyget LHA vad gäller kommandoradssyntax och utdata, för bakåtkompatibilitet med verktyg som förväntar sig vissa utdata.']),
'libboost-program-options-dev':('Bibliotek för programalternativ i C++ – standardversion',[
'Detta paket ingår i samlingen Boost C++ Libraries.',
'Ett bibliotek som låter programutvecklare hämta programalternativ, det vill säga namn/värde-par, från användaren på vanliga sätt, exempelvis via kommandoraden och konfigurationsfiler.',
'Detta är ett beroendepaket som beror på Debians standardversion av Boost, för närvarande 1.92.'])
}
short,parts=T['r-cran-modeltools']
T['r-cran-modeltools']=(short,[" ".join(parts)])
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
for r in json.loads((root/'DDTP-ranked-draft-review-input-039.json').read_text()):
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
write_json(root/'DDTP-ranked-curated-039.json',rows)
print('Curated',len(rows))
