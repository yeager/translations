"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'elixir':('Funktionellt språk med stöd för metaprogrammering',
 wrap('Elixir är ett funktionellt språk med stöd för metaprogrammering, främst avsett för att utveckla distribuerade, feltoleranta och skalbara system. Elixirs källkod kompileras till bytekod för Erlangs virtuella maskin (EVM) och kan använda Erlang-bibliotek utan särskilda anpassningar.')),
'fcitx5-hangul':('Omslag för inmatningsmetoden Hangul i fcitx5',
 wrap('Det här paketet tillhandahåller ett omslag kring Hangul-motorn för Fcitx5, som använder libhangul, biblioteket för tangentbordsinmatning av Hangul.')),
'fonts-ricty-diminished':('Typsnitt för programmering baserat på Inconsolata och Circle M+ 1m',
 wrap('Ricty Diminished är ett typsnitt baserat på Inconsolata och Circle M+ 1m, optimerat för programmering.')+P+
 '  - Använd Inconsolata för latinska tecken och typsnittet ”Circle M+ 1m” för\n    övriga tecken.\n'+
 '  - Justera breda och normalbreda tecken till exakt förhållandet 2:1,\n    motsvarande hel och halv bredd.\n'+
 '  - Utforma kommatecken, punkt, kolon, semikolon och parenteser så att de\n    tydligt skiljer sig åt och inte förväxlas.\n'+
 '  - Utforma Kanatecken med p-ljudstecken så att de syns tydligt.\n'+
 '  - Visa tankstreck och långt tankstreck som streckade linjer för att\n    undvika inmatningsfel i LaTeX.\n'+
 '  - Visa blanksteg med hel bredd som en ”ruta”. Sådana blanksteg förbises\n    ofta av användare och försvårar felsökning. Med Ricty Diminished kan\n    användarna enkelt hitta och rätta dem.'),
'freepats':('Fri uppsättning ljudpatchar för MIDI-syntes',
 wrap('Freepats är en fri uppsättning ljudpatchar som passar för MIDI-syntes. Den är ännu varken komplett eller heltäckande.')+P+
 wrap('Det här är den äldre, mindre versionen av freepats i GUS-patchformat.')),
'gnome-multi-writer':('Skriv en ISO-fil till flera USB-enheter samtidigt',
 wrap('MultiWriter kan användas för att skriva en ISO-fil till flera USB-enheter samtidigt. De enhetsstorlekar som stöds är mellan 1 Gb och 32 Gb.')+P+
 wrap('MultiWriter kan vara användbart för kvalitetstester, för att skapa en GNOME Live-avbildning till en kodträff eller för att skapa hundratals LiveUSB-enheter till en mässa.')),
'gum':('Verktyg för snygga skalskript 🎀',
 wrap('Gum tillhandahåller mycket konfigurerbara, färdiga verktyg som hjälper dig att skriva användbara skalskript och alias i dotfiles med bara några få kodrader.')),
'hunspell-eu':('Baskisk ordlista (Euskera) för hunspell',
 wrap('Det här är den baskiska ordlistan (Euskera) för stavningskontrollen hunspell.')),
'inetutils-tools':('GNU:s grundläggande nätverksverktyg (experimentellt paket)',
 wrap('Grundläggande verktyg för nätverksadministration:')+P+
 bullets(['ifconfig','hostname','dnsdomainname','logger'])+P+
 wrap('VARNING: Den nuvarande implementationen av ifconfig är inte fullt kompatibel med net-tools-versionen av ifconfig.')),
'kodi-peripheral-joystick':('Joysticksbibliotek för Kodi',
 wrap('Det här biblioteket tillhandahåller joysticksdrivrutiner och knappmappningar. Flera joystick-API:er stöds, däribland DirectX, XInput, SDL och Linux Joystick API.')),
'kodi-pvr-iptvsimple':('IPTV Simple Client, PVR-tillägg för Kodi',
 wrap('IPTV Simple Client är ett grundläggande PVR-tillägg för Kodi som tar emot direktsänd IPTV, radiokanaler och elektroniska programguider (EPG) direkt i Kodi.')+P+
 wrap('Det ger stöd för att titta på direktsänd TV och visa programguiden (EPG) via IPTV från internetleverantörer i bland annat länder som tidigare ingick i Sovjetunionen (USSR).')),
'libbibutils8':('Konverterare för bibliografifiler, delat bibliotek',
 wrap('Konverterar mellan följande bibliografiska dataformat: BibTeX, COPAC, EndNote refer, EndNote XML, Pubmed XML, ISI Web of Science, MODS från US Library of Congress, RIS och bibliografin i Word 2007.')+P+
 wrap('Det här paketet innehåller det delade bibliotek som utför huvuddelen av arbetet.')),
'libclass-errorhandler-perl':('Basklass för felhantering',
 wrap('Class::ErrorHandler tillhandahåller en felhanteringsmekanism som är tillräckligt generell för att användas som basklass för många olika objektorienterade klasser. Underklasser ärver dess två felhanteringsmetoder, error och errstr, för att kommunicera felmeddelanden tillbaka till det anropande programmet.')),
}
