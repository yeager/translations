"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'ruby-mini-magick':('Omslag kring ImageMagick med liten minnesförbrukning',
 wrap('MiniMagick är ett Ruby-bibliotek som tillhandahåller ett omslag kring ImageMagick eller GraphicsMagick och gör det möjligt att bearbeta bilder med minimal minnesanvändning. MiniMagick ger åtkomst till alla kommandoradsalternativ som ImageMagick tillhandahåller.')),
'ruby-mixlib-log':('Enkel Ruby-mixin för att skapa ett loggningsobjekt',
 wrap('Tillhandahåller ett klassbaserat objekt för loggning. Meddelanden kan skickas på olika nivåer, exempelvis warn eller error. Loggning sker som standard till STDOUT men kan också skickas till en fil med enkel inbyggd loggrotation.')),
'wob':('Lättviktsfält för volym, bakgrundsbelysning och förlopp för Wayland',
 wrap('wob är ett lättviktsfält som visas ovanpå andra fönster och kan visa volym, bakgrundsbelysning, förlopp och annat i Wayland. Det är inspirerat av xob, överlagringsfältet för X.')),
'alsaplayer-text':('Textgränssnitt för alsaplayer',
 wrap('Det här paketet tillhandahåller ett textgränssnitt för alsaplayer, en ljudspelare, och kräver inte X eller GTK+ för att köras.')),
'bbdb3':('Nyversion av BBDB Insidious Big Brother Database för Emacs',
 wrap('Det här är en nyversion av BBDB, Insidious Big Brother Database, för GNU Emacs. Det tillhandahåller en adressbok för e-postadresser, vanliga postadresser, telefonnummer och liknande. Det kan kopplas till olika e-postklienter för Emacs (Message och Mail mode, Rmail, Gnus, MH-E, Mu4e, VM, Wanderlust och notmuch). BBDB kan anpassas helt efter dina behov.')),
'elpa-hydra':('Skapa kvarvarande tangentbindningar i Emacs',
 wrap('Det här paketet för GNU Emacs kan knyta samman relaterade kommandon till en grupp korta tangentbindningar med ett gemensamt prefix, en Hydra. När du aktiverat din Hydra med prefixbindningen (basen och valfritt huvud) kan alla huvuden anropas i följd med bara en kort förlängning. Hydra kan avaktiveras med valfri bindning som inte är ett av dess huvuden, och den bindningen anropar också sitt vanliga kommando. Det gör Hydra smidigt att använda, som ett mindre läge som stänger av sig självt automatiskt.')),
'fonts-gubbi':('Gubbi, fritt typsnitt för kannadaskrift',
 wrap('Det här paketet tillhandahåller ett typsnitt för kannadaskrift (kn), som främst används i den indiska delstaten Karnataka.')+P+
 wrap('Typsnittet är en förgrening av det äldre typsnittet Kedage med många förbättringar och underhålls nu aktivt av utvecklarna.')),
'gping':('Ping med diagram',
 wrap('gping är ett grafiskt textgränssnitt för kommandot ping(1). Det är helt skrivet i Rust. Det har följande funktioner:')+'\n'+
 bullets(['Visa svarstider för flera värdar i ett diagram','Visa körtider för kommandon med flaggan --cmd i ett diagram','Anpassade färger'])),
'khard':('Adressbok för Linux-konsolen',
 wrap('Khard är en adressbok för Linux-konsolen. Det skapar, läser, ändrar och tar bort CardDAV-adressboksposter på den lokala datorn. Khard är också kompatibelt med e-postklienterna mutt och alot samt SIP-klienten twinkle.')+P+
 wrap('Det kan vara lämpligt att installera vdirsyncer för att synkronisera lokala adressböcker med en CardDAV-server.')),
'libdraco9':('Bibliotek för komprimering av 3D-geometrinät och punktmoln',
 wrap('Draco är ett bibliotek för att komprimera och dekomprimera 3D-geometrinät och punktmoln. Det är avsett att förbättra lagring och överföring av 3D-grafik.')+P+
 wrap('Draco är utformat för effektiv och snabb komprimering. Koden stöder komprimering av punkter, konnektivitetsinformation, texturkoordinater, färginformation, normaler och andra generella attribut som hör till geometrin. Med Draco kan program som använder 3D-grafik bli betydligt mindre utan att bildtroheten försämras. För användarna innebär det att program kan hämtas snabbare, att 3D-grafik i webbläsaren kan laddas snabbare och att VR- och AR-scener kan överföras med en bråkdel av bandbredden och renderas snabbt.')),
'libexprtk-dev':('Biblioteket C++ Mathematical Expression Toolkit',
 wrap('C++ Mathematical Expression Toolkit Library (ExprTk) är en motor för att tolka och utvärdera matematiska uttryck vid körning. Tolkningsmotorn stöder många former av funktionell och logisk bearbetningssemantik och är lätt att utöka.')),
'libglewmx1.13':('OpenGL Extension Wrangler (flera renderingskontexter)',
 wrap('Mer information om GLEW finns i beskrivningen av paketet libglewmx-dev.')+P+
 wrap('Det här paketet innehåller körningsfiler som byggts med alternativet GLEW_MX och ger stöd för trådsäker användning av flera renderingskontexter.')),
}
