"""Contextual Swedish translations of cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'python3-gffutils':('Arbeta med GFF- och GTF-filer i en flexibel databasram',
 wrap('Ett Python-paket för att arbeta med och bearbeta filer i formaten GFF och GTF som vanligen används för genomannoteringar. Filerna läses in i en sqlite3-databas, vilket gör det möjligt att bearbeta hierarkiska egenskaper (till exempel gener, transkript och exoner) på ett mycket mer komplext sätt än med enbart ren text.')),
'python3-libqcow':('Bibliotek för åtkomst till QEMU:s Copy-On-Write-format – Python 3-bindningar',
 wrap('libqcow är ett bibliotek för åtkomst till QEMU:s Copy-On-Write-format (QCOW) för avbilder.')+P+
 wrap('Det här paketet innehåller Python 3-bindningar för libqcow.')),
'python3-powerline-gitstatus':('Git-segment för Powerline för Python (3.x)',
 wrap('Powerline är en insticksmodul för statusraden i vim och tillhandahåller statusrader och kommandoprompter för flera andra program, inklusive zsh, bash, tmux, IPython, Awesome och Qtile.')+P+
 wrap('Det här paketet innehåller Git-segmentet som visar status för en Git-arbetskopia för Python 3.x.')),
'python3-rtmidi':('Python-omslag för C++-biblioteket RtMidi skrivet med Cython',
 wrap('Python-bindningen för RtMidi är implementerad med Cython och ger ett tunt omslag kring RtMidis C++-gränssnitt. API:et är i stort sett detsamma som C++-gränssnittet, men namngivningen av klasser, metoder och parametrar har anpassats till Pythons namnkonventioner.')),
'python3-statsmodels-lib':('Implementationer på låg nivå och bindningar för statsmodels för Python 3',
 wrap('Statsmodels är en Python-modul för skattning av statistiska modeller.')+P+
 wrap('Det här paketet innehåller interna bibliotek för python3-statsmodels. Användare ska inte behöva installera det direkt.')),
'r-cran-rjson':('GNU R-paket för konvertering mellan R- och JSON-objekt',
 wrap('Det här paketet gör det möjligt att konvertera R-objekt till och från formatet JavaScript Object Notation (JSON). Konverteringen kan göras från en fil eller direkt från en URL. Det finns två implementationer, en snabb i C och en långsammare i R.')),
'raysession':('Sessionshanterare för ljudprogram',
 wrap('Ray Session är en sessionshanterare för GNU/Linux för ljudprogram som Ardour, Carla, QTractor och Non-Timeline.')+P+
 wrap('Det använder samma API som Non Session Manager, så program som är kompatibla med NSM är också kompatibla med Ray Session. Precis som i Non Session Manager är principen att läsa in ljudprogram tillsammans och sedan kunna spara eller stänga alla dokument gemensamt.')+P+
 wrap('Ray Session erbjuder några ytterligare funktioner:')+P+bullets([
 'Fabriksmallar för program som är kompatibla med NSM och LASH',
 'Möjlighet att spara valfri klient som mall','Spara en session som mall',
 'Ge filerna mer lättlästa namn','Kom ihåg om klienten startades eller inte',
 'Avbryt sessionen när som helst under nästan hela förloppet',
 'Ändra huvudmappen för sessioner i det grafiska gränssnittet (GUI)',
 'Möjlighet att tvångsavsluta en klient (KILL) om en normal avslutning tar för lång tid',
 'Knappen Öppna sessionsmapp (öppnar standardfilhanteraren)'])+P+
 wrap('Ray Session utvecklas av houston4444 med Python 3 och Qt 6.')),
'ruby-classifier-reborn':('Efterföljare till Ruby::Classifier',
 wrap('Classifier är en allmän modul för Bayes-klassificering och andra typer av klassificering. Classifier Reborn är en förgrening av den ursprungliga Classifier som utvecklas mer aktivt.')+P+
 wrap('Det här paketet tillhandahåller en Bayes-klassificerare och ett indexeringsverktyg för latent semantisk analys. Bayes-klassificerare är träffsäkra, snabba och har måttliga minneskrav. Verktyg för latent semantisk indexering är inte lika snabba eller lika minnessnåla som Bayes-klassificerare, men är mer flexibla och erbjuder snabb sökning, identifiering av kluster och semantisk textanalys som teoretiskt simulerar mänskligt lärande.')),
'ruby-colorator':('Utökningar av String för terminalfärger',
 wrap('Ett Ruby-bibliotek som färglägger text i terminalen.')+P+
 wrap('Det finns många gems med liknande funktioner, men inget har ett lika enkelt API som detta. Anropa bara `"string".color` så färgläggs texten.')),
'ruby-fast-stemmer':('Snabb Porter-stamningsalgoritm baserad på C för Ruby',
 wrap('Fast-stemmer är ett enkelt omslag kring Porters stamningsalgoritm med stöd för flera trådar.')+P+
 wrap('Det här paketet lägger till metoden String::stem och är en storleksordning snabbare och använder mycket mindre minne än stamningsverktyget implementerat i ren Ruby.')),
'ruby-jekyll-sass-converter':('Grundläggande Sass-konverterare för Jekyll',
 wrap('Det här paketet tillhandahåller en grundläggande Sass-konverterare för Jekyll. Mer information om användningen finns på följande webbplats: Jekylls dokumentation om resurser: http://jekyllrb.com/docs/assets/')),
'ruby-jekyll-watch':('Bygg om din Jekyll-webbplats när en fil ändras',
 wrap('Jekyll::Watch är en insticksmodul för att bygga om din Jekyll-webbplats när en fil ändras med växeln `--watch`.')),
}
