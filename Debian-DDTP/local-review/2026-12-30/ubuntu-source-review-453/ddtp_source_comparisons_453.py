"""Locally compared desktop and synchronization descriptions."""
from ddtp_source_comparisons_446 import wrap,paras,bullets

REVIEW={
 'deluge':('BitTorrent-klient med flera gränssnitt (metapaket)',
  wrap('Deluge är en BitTorrent-klient skriven i Python. Den använder en klient/server-modell med flera användargränssnitt som kan ansluta till en deluge-daemon utan grafiskt gränssnitt på en server:')+
  '\n .\n'+bullets(['deluge-gtk: grafiskt gränssnitt med GTK','deluge-console: textgränssnitt med ncurses',
   'deluge-web: webbgränssnitt'],'*')+'\n .\n'+
  wrap('Det här är ett metapaket som beror på det grafiska gränssnittet och bakgrundsprocessen för att köra deluge på en enda dator.')),
 'logiops':('Konfigurationsverktyg för Logitech-möss och tangentbord',
  wrap('logiops är ett konfigurationsverktyg för Logitech-möss och tangentbord, liknande Logitech Control Center och Solaar. Till skillnad från Solaar stöder det inte hantering av Unifying Receiver, utan endast HID++ 2.0+-enheter. Följande modeller stöds:')+
  '\n'+bullets(['MX Master 3','MX Master 2S','MX Master','MX Vertical','MX Ergo','M720','M590','T400'],'*')),
 'awesome-extra':('Ytterligare moduler för awesome',
  wrap('Det här är en uppsättning ytterligare moduler för fönsterhanteraren awesome.')+'\n .\n'+
  wrap('Den innehåller:')+'\n'+bullets([
   'bashets: använd dina skalskript som innehållskällor för komponenter',
   'flaw: objektorienterat bibliotek med ett tunt abstraktionslager ovanpå awesomes komponenter',
   'cyclefocus: metoder för att växla mellan senast använda klienter',
   'freedesktop: modul för stöd för menyer och skrivbordsikoner från Freedesktop.org',
   'obvious: flera komponenter, exempelvis Wi-Fi-länkkvalitet och batterianvändning, som ersätter wicked',
   'revelation: funktioner liknande Exposé','tyrannical: enkel motor för tagghantering',
   'vicious: komponenthanterare'],'*')),
 'offlineimap3':('Synkronisering av IMAP/Maildir med stöd för läsning',
  '\n .\n'.join([
   wrap('OfflineIMAP förenklar din e-postläsning. Med OfflineIMAP kan du:'),
   bullets(['läsa samma brevlåda från flera datorer och automatiskt få ändringar som borttagningar återspeglade på alla datorer'],'*'),
   bullets(['använda olika e-postklienter för att läsa en enda brevlåda'],'*'),
   bullets(['läsa e-post utan anslutning, exempelvis på en bärbar dator, och synkronisera alla ändringar när du ansluter igen'],'*'),
   bullets(['läsa IMAP-post med e-postläsare som saknar IMAP-stöd'],'*'),
   bullets(['använda SSL (säkra anslutningar) för att läsa IMAP-post även om läsaren saknar SSL-stöd'],'*'),
   bullets(['synkronisera e-post med en helt säker och feltolerant algoritm'],'*'),
   bullets(['anpassa vilka brevlådor som synkroniseras med reguljära uttryck eller listor'],'*'),
   bullets(['synkronisera e-post två till fyra gånger snabbare än med andra verktyg eller andra e-postläsares interna IMAP-stöd'],'*'),
   wrap('Kort sagt låter OfflineIMAP dig läsa e-post på det sätt DU vill.'),
   wrap('Det här är Python 3-portningen av offlineimap.')])),
 'python3-installer':('Python-bibliotek för att packa upp och installera wheel-paket',
  wrap('”installer” är ett lågnivåbibliotek för att installera ett Python-paket från en wheel-distribution. Wheel är den grundläggande enheten för distribution av Python-moduler till slutanvändare. Biblioteket tillhandahåller grundfunktioner och abstraktioner för att hantera wheel-filer och installera paket från dem, däribland:')+
  '\n .\n'+bullets(['Logik för att ”packa upp” en wheel-fil, det vill säga installera den.',
   'Abstraktioner för olika delar av uppackningsprocessen.','Enkla, utökningsbara implementationer av abstraktionerna.',
   'Plattformsoberoende generering av omslutande Python-skript.'],'*')),
 'haruna':('Videospelare byggd med Qt/QML ovanpå libmpv',
  wrap('Haruna är en videospelare med öppen källkod som bygger på Qt/QML och libmpv.')+'\n .\n'+
  wrap('Jämfört med andra gränssnitt för videospelare har det bland annat följande särskilda funktioner:')+'\n'+bullets([
   'Spela upp videor på nätet via youtube-dl','Visa eller dölj spellistan när pekaren förs över den; listan läggs ovanpå videon',
   'Hoppa automatiskt över kapitel som innehåller vissa ord','Konfigurerbara kortkommandon och musknappar',
   'Hoppa snabbt till nästa kapitel genom att mittklicka på förloppsfältet'])),
 'python3-audioread':('Python 3-paket för ljudavkodning med valfri bakände',
  wrap('Avkoda ljudfiler med den bakände som finns tillgänglig. Biblioteket för Python 3 stöder för närvarande:')+
  '\n .\n'+bullets(['FFmpeg via kommandoradsgränssnittet ffmpeg.',
   'Standardbibliotekets moduler wave och aifc (för WAV- och AIFF-filer).'],'*')),
 'elpa-haskell-mode':('Huvudläge för att redigera Haskell i Emacs',
  wrap('Ett huvudläge för redigering av Haskell, det funktionella programmeringsspråket, i Emacs.')+'\n .\n'+
  wrap('Viktiga funktioner:')+'\n'+bullets(['Syntaxmarkering (font lock)',
   'Automatisk indragning','Löpande dokumentation','Interaktion med en underordnad ghci- eller hugs-instans',
   'Söker igenom deklarationer och placerar dem i en meny'],'-')),
 'libhueplusplus1':('Enkelt C++-bibliotek för att styra Philips Hue-lampor',
  wrap('Ett enkelt och lättanvänt bibliotek för Philips Hue-lampor.')+'\n'+
  wrap('Funktioner:')+'\n'+bullets(['Hitta bryggor med SSDP eller ange en IP-adress manuellt',
   'Alla vanliga lampfunktioner (ljusstyrka, färg, temperatur)',
   'Utökade alert()-funktioner som signalerar med en viss färg, exempelvis för aviseringar',
   'Stöd för sensorer, regler, grupper, scener och scheman','Strömning med underhållningsläge',
   'Dokumenterat med doxygen','Testat med Google Test, Google Mock och gcov/lcov'],'-')),
 'liferea':('Flödes-, nyhets- och poddklient med stöd för insticksmoduler',
  wrap('Liferea är en flödesläsare, nyhetsläsare och poddklient som samlar innehållet från dina favoritprenumerationer på webben i ett enkelt gränssnitt med inbyggd grafisk webbläsare. Det är lätt att organisera och bläddra i.')+
  '\n'+wrap('Det stöder:')+'\n'+bullets([
   'Samla flöden i alla större syndikeringsformat, inklusive RSS/RDF, Atom och CDF',
   'Synkronisera flöden mellan enheter, med stöd för TinyTinyRSS och TheOldReader',
   'Hämta artiklar för offlineläsning','Spara rubriker permanent i nyhetsfack',
   'Spela upp poddar direkt i Lifereas webbläsargränssnitt',
   'Integration med sociala nätverk och webben så att du kan dela favoritartiklar på Facebook, Google+, Reddit, Twitter, Slashdot, Digg, Yahoo och många fler'],'*')+
  '\n .\n'+wrap('Liferea är en förkortning av Linux Feed Reader.')),
}
