"""Source comparisons for the next Popcon-prioritized descriptions."""
from ddtp_source_comparisons_446 import wrap, paras, bullets
N = chr(10)
P = N+' .'+N
REVIEW = {
 'smb4k': ('Avancerad webbläsare för Samba-delningar (SMB)',
  wrap('Smb4K är en avancerad webbläsare för nätverksgrannskapet. Den använder Samba-sviten för att komma åt delningar i det lokala nätverksgrannskapet. Syftet är att erbjuda ett lättanvänt program med så många funktioner som möjligt.')+
  P+wrap('Funktioner:')+N+bullets([
   'Sökning efter (aktiva) arbetsgrupper, värdar och delningar',
   'Stöd för filsystemen CIFS (Linux) och SMBFS (FreeBSD)',
   'Montering och avmontering av delningar',
   'Åtkomst till filer på en monterad delning via en filhanterare eller terminal',
   'Automatisk identifiering av externa monteringar och avmonteringar',
   'Återmontering av tidigare använda delningar när programmet startas',
   'Diverse information om fjärrobjekt i nätverket och monterade delningar',
   'Nätverkssökning','Stöd för WINS-servrar','Förhandsvisning av innehållet i en delning',
   'Flera metoder för att hämta den första listan över arbetsgrupper och domäner',
   'Standardinloggning','Särskild hantering av hemkatalogsdelningar',
   'Bokmärkning av favoriter och organisering av dem i grupper',
   'Stöd för avancerade Samba-alternativ','Stöd för skrivardelningar','Stöd för KWallet',
   'Synkronisering av en fjärrdelning med en lokal kopia och omvänt',
   'Anpassade alternativ för enskilda servrar och delningar',
   'Stöd för bärbara datorer via hårdvaruramverket Solid'])),
 'autotalent': ('LADSPA-insticksmodul för tonhöjdskorrigering',
  wrap('Autotalent är en insticksmodul för tonhöjdskorrigering i realtid. Användaren kan ange vilka toner en sångare får träffa, och Autotalent ser till att tonerna blir rätt. Det kan användas för mer ovanliga effekter, som Cher- eller T-Pain-effekten, för att få rösten att låta som en chiptune, lägga till konstgjort vibrato eller ändra formanterna. Autotalent kan också användas som harmoniserare som sjunger med dig i tonarten. Du kan även ändra en melodis skala mellan dur och moll eller byta musikalisk modus.')+
  P+wrap('Autotalent är från grunden utformat för att bearbeta melodier, oavsett om de sjungs eller spelas på ett instrument. Med en monofonisk källa (en melodi i ett enda enkanalsspår) kan du vanligen förvänta dig bra resultat. Vid bearbetning av flerstämmig sång bör du därför använda det separat på varje monofonisk stämma. Om du försöker stämma eller tonhöjdsförskjuta ett helt ackord med en enda instans av modulen, vilket den inte är avsedd för, får du höra ett grynigt och obehagligt ljud.')),
 'cme': ('Kontrollera eller redigera konfigurationsdata med Config::Model',
  wrap('cme tillhandahåller ett kommando för att kontrollera eller redigera konfigurationsdata med Config::Model.')+
  P+wrap('cme och Config::Model är modulära. Vilka konfigurationsdata du kan redigera beror på installerade paket, till exempel:')+N+bullets([
   'Konfiguration för ssh-klient eller ssh-demon: libconfig-model-openssh-perl',
   'Konfiguration för approx: libconfig-model-approx-perl',
   'Konfiguration för lcdproc: libconfig-model-lcdproc-perl',
   'Konfiguration för popcon: ingår i libconfig-model-perl',
   'Konfiguration för systemd: ingår i libconfig-model-systemd-perl'])+
  P+wrap('Vissa program som cme kan hantera:')+N+bullets([
   'Debian-paketfiler: libconfig-model-dpkg-perl',
   'Multistrap-filer: ingår i libconfig-model-perl'])+
  P+wrap('Du kan också välja användargränssnitt:')+N+bullets([
   'Grafiskt, baserat på Tk: libconfig-model-tkui-perl',
   'Baserat på curses: libconfig-model-cursesui-perl',
   'Enkelt skal: ingår i libconfig-model-perl'])+
  P+wrap('Du kan också underhålla själva konfigurationsmodellen med libconfig-model-itself-perl.')),
 'libjgoodies-forms-java': ('Ramverk för layout och utformning av Swing-paneler',
  wrap('Ramverket JGoodies Forms hjälper dig att snabbt och konsekvent utforma eleganta Swing-paneler. Det gör enkla saker lätta och svåra saker möjliga, bra design lätt och dålig design svår.')+
  P+wrap('Viktigaste fördelarna:')+N+bullets([
   'Kraftfull, flexibel och exakt layout','Lätt att använda och ganska lätt att lära sig',
   'Snabbare framtagning av gränssnitt','Mer lättläst gränssnittskod',
   'Bättre efterlevnad av stilriktlinjer'],'*')),
 'maildrop': ('E-postleveransagent med filtrering (set-GID=mail)',
  wrap('maildrop är en e-postleveransagent (MDA), ett program som läser ett e-postmeddelande från standardindata och sedan levererar det till din brevlåda.')+
  P+wrap('maildrop kan leverera e-post i både mbox- och maildir-format. Det kan läsa instruktioner från en fil som anger hur leveranser ska loggas och inkommande e-post filtreras, till exempel för att leverera till andra brevlådor, vidarebefordra meddelanden eller skicka dem genom externa program.')+
  P+wrap('Det utför samma uppgifter som procmail, men till skillnad från procmail använder maildrop ett strukturerat filtreringsspråk som är något lättare att läsa. Andra skillnader är att maildrop inte hoppar över syntaxfel i filterfiler utan skjuter upp meddelandena för senare behandling, och att det använder resurser effektivare vid bearbetning av e-post genom att inte läsa in stora meddelanden direkt i minnet.')+
  P+wrap('maildrop i det här paketet har rättigheterna "rwxr-sr-x" (set-GID) och ägs av "root:mail".')+
  P+wrap('maildrop levereras också med följande program:')+
  P+bullets([
   'reformail, ett verktyg för att formatera om e-post som kan identifiera dubbletter, ändra meddelandehuvuden, dela brevlådor i enskilda meddelanden och skapa automatiska svar',
   'maildirmake, som skapar maildir-kataloger och mappar',
   'deliverquota, som levererar e-post till maildir-kataloger med hänsyn till programvarans kvoter',
   'reformime, ett verktyg för att formatera om MIME-meddelanden',
   'makemime, som skapar MIME-formaterade meddelanden av godtycklig komplexitet',
   'lockmail, som skapar dot-lock-lås, fillås och C-Client-mapplås',
   'mailbot, ett verktyg för automatiska svar med MIME-stöd'],'*')),
 'squashfs-tools-ng': ('Ny uppsättning verktyg för SquashFS-avbilder',
  wrap('SquashFS är ett hårt komprimerat skrivskyddat filsystem för Linux, optimerat för liten storlek och hög packningsgrad. Det används ofta i inbyggda system och startbara live-medier.')+
  P+wrap('SquashFS stöder många komprimeringsformat, som zstd, xz, zlib och lzo, för både data och metadata. Det har många funktioner som förväntas av vanliga filsystem, till exempel utökade attribut och stöd för NFS-export.')+
  P+wrap('Som namnet antyder är detta en annan uppsättning användarrymdsverktyg än den ursprungliga för SquashFS. Några av funktionerna som främst skiljer paketet från originalet är:')+N+bullets([
   'Reproducerbara SquashFS-avbilder, det vill säga deterministisk packning utan lokala tidsstämplar',
   'Fillistor i stil med Linux `gen_init_cpio` för detaljerad styrning av filsystemets innehåll, rättigheter och ägarskap utan att behöva återskapa filsystemet lokalt, särskilt rättigheterna',
   'Stöd för SELinux-kontextfiler (se selabel_file(5)) för att skapa SELinux-etiketter'])),
 'elpa-jinja2-mode': ('Emacs-huvudläge för redigering av Jinja2-kod',
  wrap('Paketet tillhandahåller ett huvudläge i Emacs för Jinja2 med:')+
  P+bullets(['Syntaxfärgning','SGML/HTML-integration','Indrag som fungerar med SGML'])),
 'elpa-js2-mode': ('Emacs-läge för redigering av JavaScript-program',
  wrap('Det här redigeringsläget för JavaScript stöder:')+
  P+bullets([
   'Hela JavaScript-språket till och med version 1.7',
   'De flesta Rhino- och SpiderMonkey-tillägg från 1.5 till 1.7',
   'Exakt syntaxfärgning med en rekursiv nedstigningsparser',
   'Rapportering av syntaxfel och varningar i strikt läge',
   'Indrag som växlar mellan möjliga indragspunkter',
   'Smart radbrytning i kommentarer och strängar',
   'Kodvikning:'],'-')+N+
  '    - Visa vissa eller alla funktionskroppar som {...}'+N+
  '    - Visa vissa eller alla blockkommentarer som /*...*/'+N+
  bullets(['Kontextkänslig menyrad och snabbmenyer',
   'Kodbläddring med paketet imenu',
   'Skrivhjälp, till exempel infogning av matchande klamrar och parenteser',
   'Många anpassningsalternativ'])),
 'ste-plugins': ('Stödmoduler för stereo i LADSPA',
  wrap('Paketet innehåller en uppsättning stereomoduler:')+
  P+bullets(['Stereobredd','Stereobalans och panorering'],'*')),
}
_s, _l = REVIEW['autotalent']
REVIEW['autotalent'] = (_s, _l.replace('ett enda enkanalsspår', 'ett enda 1-kanalsspår'))
_s, _l = REVIEW['libjgoodies-forms-java']
REVIEW['libjgoodies-forms-java'] = (_s, _l.replace('Viktigaste fördelarna:'+N, 'Viktigaste fördelarna:'+P))
_s, _l = REVIEW['ste-plugins']
REVIEW['ste-plugins'] = (_s, _l.replace(P, N))
