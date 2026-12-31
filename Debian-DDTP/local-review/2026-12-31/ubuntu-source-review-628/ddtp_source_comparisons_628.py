"""Contextual Swedish translations of cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'vitetris':('Virtuell terminalklon av *tris',
 wrap('Vitetris är ett terminalbaserat Tetris-spel. Det kan spelas av en eller två spelare över nätverket eller på samma tangentbord.')+P+
 wrap('Vitetris har fler funktioner och alternativ än man kan vänta sig av ett enkelt textlägesspel. Fullständig kontroll över inmatningen, anpassningsbart utseende och nätverksspel där båda spelarna kan välja svårighetsgrad (nivå och höjd) gör att du inte blir besviken, såvida du inte måste ha ljud eller helt enkelt ogillar Tetris.')+P+
 wrap('Rotation, poängräkning, nivåer och hastighet bör likna de tidiga Tetris-spelen från Nintendo, med tillägg av en kort låsfördröjning som gör det möjligt att spela på högre nivåer. Det går inte att hindra en bricka från att någonsin låsas genom att missbruka återställningar av låsfördröjningen.')),
'vsmartcard-vpcd':('Kortläsardrivrutin för PCSC-lite',
 wrap('vpcd låter smartkortsprogram komma åt vpicc via PC/SC-API:et. Som standard öppnar vpcd platser för kommunikation med flera vpicc på localhost på portarna 35963 och 35964.')+P+
 wrap('vpicc behöver inte köras på samma dator som vpcd utan kan till exempel ansluta över internet.')),
'welle.io':('DAB/DAB+-programvaruradio',
 wrap('Det här är en programvarudefinierad radio (SDR) för DAB och DAB+ med öppen källkod och stöd för rtl-sdr (RTL2832U) och airspy. Den stöder skärmar med hög DPI och pekskärmar och körs även på billiga datorer som Raspberry Pi 2/3 och kinesiska Windows 10-surfplattor för 100 €.')),
'wlrctl':('Kommandoradsverktyg för olika wlroots-tillägg till Wayland',
 wrap('wlrctl stöder protokollen foreign-toplevel-mangement (fönster-/toppnivåkommando), virtual-keyboard (tangentbordskommando) och virtual-pointer (pekarkommando).')),
'wpagui':('Grafiskt användargränssnitt för wpa_supplicant',
 wrap('wpagui tillhandahåller ett Qt-gränssnitt för att välja vilket konfigurerat nätverk du vill ansluta till. Det ger också ett sätt att bläddra bland sökresultat för 802.11-SSID, en historiklogg över händelsemeddelanden från wpa_supplicant och ett sätt att lägga till eller redigera wpa_supplicant-nätverk.')),
'xmlcopyeditor':('Snabb och fri XML-redigerare med validering',
 wrap('XML Copy Editor är en XML-redigerare inriktad på att redigera dokumentmärkspråk som DITA, DocBook och WordprocessingML. Det har stöd för validering med DTD/XML Schema/RELAX NG, XSLT, XPath, snygg formatering, syntaxmarkering, hopfällning, taggkomplettering och tagglåsning samt stavnings- och stilkontroll.')),
'xrestop':('Övervakare av resursanvändning på X11-servern',
 wrap('xrestop använder X-Resource-tillägget för att tillhandahålla top(1)-liknande statistik för varje ansluten X11-klients resursanvändning på serversidan. Det är avsett som utvecklarverktyg för effektivare resursanvändning på servern och för felsökning av resursläckor på serversidan.')+P+
 wrap('xrestop kräver X-Resource-tillägget, som stöds av XFree86 4.3 och senare samt av freedesktop.orgs X-server.')),
'3cpio':('Hantera initrd-cpio-arkiv',
 wrap('3cpio är ett verktyg för att hantera initramfs-cpio-filer för Linuxkärnan. Linuxkärnans initramfs-buffertformat bygger på cpio-formaten newc eller crc. Flera cpio-arkiv kan sammanfogas och det sista arkivet kan komprimeras. Olika komprimeringsalgoritmer kan användas beroende på vilket stöd som kompilerats in i Linuxkärnan. 3cpio är anpassat för initramfs-cpio-filer och kommer inte att få stöd för andra cpio-format.')+P+
 wrap('3cpio stöder att skapa, undersöka och lista initramfs-cpio-arkiv samt extrahera deras innehåll.')),
'acetoneiso':('Funktionsrikt program för att montera och hantera CD- och DVD-avbilder',
 wrap('AcetoneISO gör det möjligt att enkelt använda olika slags CD- och DVD-avbilder på datorn som om de hade bränts till riktiga skivor. Du kan använda programmet för att montera och hantera CD- och DVD-avbilder. Skivavbildsformat som stöds är ISO, BIN, NRG, MDF och IMG.')),
'ani-cli':('Bläddra bland och titta på anime på kommandoraden',
 wrap('Med ani-cli kan man bekvämt titta på anime (ensam eller med vänner) från kommandoraden. Det hämtar videokällor från allmanga genom skrapning. Det fungerar med både mpv och vlc.')),
'apt-dater':('Terminalbaserad hanterare av fjärruppdateringar av paket',
 wrap('apt-dater tillhandahåller ett lättanvänt ncurses-gränssnitt för att hantera paketuppdateringar på ett stort antal fjärrvärdar med SSH och apt-dater-host. Det stöder hanterade värdar baserade på Debian samt system baserade på openSUSE och CentOS.')),
'aspell-bn':('Bengalisk (bn) ordlista för GNU Aspell',
 wrap('Det här paketet innehåller de filer som krävs för att lägga till stöd för bengali (bn) i stavningskontrollen GNU Aspell.')+P+
 wrap('Den här ordlistan utvecklas av Ankur Group.')),
'convertall':('Mycket flexibel enhetskonverterare',
 wrap('Med ConvertAll kan du konvertera valfri enhet i den stora databasen till vilken annan kompatibel enhet som helst. Vill du konvertera från tum per årtionde går det bra. Eller från meterpund. Eller från kubiknautiska mil. Enheterna behöver inte vara begripliga för någon annan.')),
'develock-el':('Ytterligare font-lock-nyckelord för utvecklare i Emacs',
 wrap('Develock är ett underläge som låter font-lock markera inledande och avslutande blanktecken, långa rader och avvikelser i filbufferten för Lisp-lägen, ChangeLog-läge, Texinfo-läge, C-lägen, OCaml-läge, Coq-läge, LaTeX-läge, Java-läge, Jde-mode, CPerl-läge, Perl-läge, Python-läge, Groovy-läge, HTML-lägen och vissa Mail-lägen.')),
'erlang-wx':('Erlang/OTP-bindningar för wxWidgets',
 wrap('Programmet wxErlang är ett API för att skriva grafiska användargränssnitt med wxWidgets.')),
}
